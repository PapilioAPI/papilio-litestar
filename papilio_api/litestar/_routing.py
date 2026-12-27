from collections.abc import Sequence
from typing import ClassVar

from litestar.handlers import BaseRouteHandler, HTTPRouteHandler
from litestar.openapi.datastructures import ResponseSpec
from litestar.types import ControllerRouterHandler

from papilio_api.ratelimit._decorator import Limit

from ..errors import ErrorHandlers, FailureStatus
from ..errors._mapping import mappings, statuses
from ..responses import Failure
from ._native import Controller as NativeController
from ._native import Router as NativeRouter
from .errors._mapping import translate


class Controller(NativeController):
    limits: ClassVar[Sequence[Limit]] = ()

    error_handlers: ClassVar[ErrorHandlers] = {}
    failures: ClassVar[Sequence[FailureStatus]] = ()

    def get_route_handlers(self) -> list[BaseRouteHandler]:
        routes = super().get_route_handlers()
        for route in routes:
            if not isinstance(route, HTTPRouteHandler):
                continue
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
