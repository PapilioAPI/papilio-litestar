from collections.abc import Awaitable, Callable, Sequence
from typing import ClassVar

from litestar.connection import ASGIConnection
from litestar.datastructures import State
from litestar.handlers import BaseRouteHandler, HTTPRouteHandler
from litestar.openapi.datastructures import ResponseSpec
from litestar.types import ControllerRouterHandler
from papilio_http.auth import AuthStore, protection
from papilio_http.errors import ErrorHandlers, FailureStatus
from papilio_http.errors.mapping import mappings, statuses
from papilio_http.ratelimit.limits import Limit
from papilio_http.responses import Failure

from ._native import Controller as NativeController
from ._native import Router as NativeRouter
from .errors._mapping import translate


def _guard(verify: Callable[..., Awaitable[object]]):
    async def guard(
        connection: ASGIConnection[BaseRouteHandler, object, object, State],
        handler: BaseRouteHandler,
    ) -> None:
        connection.scope["user"] = await verify(connection)

    return guard


class Controller(NativeController):
    auth_store: ClassVar[AuthStore | None] = None
    auth: ClassVar[bool] = False
    scope: ClassVar[str] = ""
    perms: ClassVar[object] = None
    limits: ClassVar[Sequence[Limit]] = ()

    error_handlers: ClassVar[ErrorHandlers] = {}
    failures: ClassVar[Sequence[FailureStatus]] = ()

    def get_route_handlers(self) -> list[BaseRouteHandler]:
        routes = super().get_route_handlers()
        for route in routes:
            if not isinstance(route, HTTPRouteHandler):
                continue
            verify = protection(
                self.auth_store,
                self.auth or route.opt.get("auth", False),
                (self.scope, self.perms),
                (route.opt.get("scope", self.scope), route.opt.get("perms")),
            )
            if verify:
                route.guards = [_guard(verify), *(route.guards or [])]  # pyright: ignore[reportUnknownMemberType]
            local = route.opt.get("error_handlers", {})
            handlers = mappings(self.error_handlers, local)
            failures = (*self.failures, *route.opt.get("failures", ()))
            if handlers:
                converted = {key: translate(value) for key, value in handlers.items()}
                native = route.exception_handlers  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
                route.exception_handlers = {**converted, **(native or {})}
            codes = statuses(handlers, failures)
            if codes:
                responses = {
                    code: ResponseSpec(data_container=Failure, generate_examples=False)
                    for code in sorted(codes)
                }
                route.responses = {**responses, **(route.responses or {})}
        return routes

    def as_router(self) -> NativeRouter:
        router = super().as_router()
        if self.limits:
            router.opt["papilio_limits"] = self.limits
        return router


class Router(NativeRouter):
    def __init__(
        self,
        path: str,
        *,
        route_handlers: Sequence[ControllerRouterHandler],
        limits: Sequence[Limit] = (),
        **options: object,
    ) -> None:
        super().__init__(path, route_handlers=route_handlers, **options)  # pyright: ignore[reportArgumentType, reportUnknownMemberType]
        if limits:
            self.opt["papilio_limits"] = limits
