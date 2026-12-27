from collections.abc import Awaitable, Callable
from typing import TypeVar

from dishka import AsyncContainer
from litestar.connection import ASGIConnection
from litestar.datastructures import State
from litestar.handlers import BaseRouteHandler

from ....errors import UnauthorizedError
from ....permissions import Authorizer, Verifier

_User = TypeVar("_User")
_Connection = ASGIConnection[BaseRouteHandler, object, object, State]


def authenticate(service: type[Verifier[_User]]):
    """Provide an opt-in bearer guard and populate the native request user."""

    async def current(connection: _Connection, _: BaseRouteHandler) -> _User:
        scheme, separator, token = connection.headers.get("authorization", "").partition(" ")
        token = token.strip()
        if not separator or scheme.lower() != "bearer" or not token:
            raise UnauthorizedError(challenge="Bearer")
        container: AsyncContainer = connection.state.dishka_container
        verifier = await container.get(service)
        user = verifier.verify(token)
        if user is None:
            raise UnauthorizedError(challenge="Bearer")
        connection.scope["user"] = user
        return user

    return current


def authorize(
    identity: Callable[[_Connection, BaseRouteHandler], Awaitable[_User]],
    service: type[Authorizer[_User]],
):
    def require(scope: str, permission: int):
        if not scope or permission <= 0:
            raise ValueError("Expected a scope and a positive permission mask")

        async def guard(connection: _Connection, handler: BaseRouteHandler) -> None:
            user = await identity(connection, handler)
            container: AsyncContainer = connection.state.dishka_container
            authorizer = await container.get(service)
            await authorizer.authorize(user, scope, permission)

        return guard

    return require
