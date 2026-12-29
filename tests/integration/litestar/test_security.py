import pytest
from litestar.connection import ASGIConnection
from litestar.datastructures import State
from litestar.handlers import BaseRouteHandler

from papilio_litestar import Litestar, get
from papilio_litestar.inputs import Request
from papilio_litestar.security import (
    AbstractAuthenticationMiddleware,
    AuthenticationResult,
    NotAuthorizedException,
    PermissionDeniedException,
)
from papilio_litestar.testing import AsyncTestClient, assert_headers

_Connection = ASGIConnection[BaseRouteHandler, object, object, State]


class ExampleAuthentication(AbstractAuthenticationMiddleware):
    async def authenticate_request(self, connection: _Connection) -> AuthenticationResult:
        authorization = connection.headers.get("authorization")
        if authorization not in ("Bearer reader", "Bearer guest"):
            raise NotAuthorizedException(headers={"WWW-Authenticate": "Bearer"})
        return AuthenticationResult(user=authorization.removeprefix("Bearer "), auth=None)


async def require_reader(connection: _Connection, _: BaseRouteHandler) -> None:
    if connection.user != "reader":
        raise PermissionDeniedException()


@pytest.mark.anyio
async def test_authentication_and_permission_guards_use_litestar_hooks() -> None:
    @get("/reports", guards=[require_reader])
    async def reports(request: Request[str, None, State]) -> dict[str, str]:
        return {"actor": request.user}

    app = Litestar(route_handlers=[reports], middleware=[ExampleAuthentication])
    async with AsyncTestClient(app=app) as client:
        anonymous = await client.get("/reports")
        denied = await client.get("/reports", headers={"Authorization": "Bearer guest"})
        accepted = await client.get("/reports", headers={"Authorization": "Bearer reader"})

    assert anonymous.status_code == 401
    assert_headers(anonymous, {"WWW-Authenticate": "Bearer"})
    assert denied.status_code == 403
    assert (accepted.status_code, accepted.json()) == (200, {"actor": "reader"})


@pytest.mark.anyio
@pytest.mark.parametrize("contract", [False, True])
async def test_request_scoped_service_guard(contract: bool) -> None:
    from dishka import Provider, Scope, make_async_container
    from papilio_http.auth import Verifier
    from papilio_http.errors import ForbiddenError

    from papilio_litestar import error_handlers
    from papilio_litestar.dependencies.dishka import authenticate, authorize, setup_dishka

    class Tokens:
        def verify(self, token: str) -> str:
            return token

    class Policy:
        async def authorize(self, user: object, key: str, mask: int) -> None:
            if (user, key, mask) != ("reader", "reports", 1):
                raise ForbiddenError()

    identity = authenticate() if contract else authenticate(Tokens)
    require = authorize(identity, Policy)

    @get("/reports", guards=[require("reports", 1)])
    async def reports(request: Request[str, None, State]) -> str:
        return request.user

    provider = Provider(scope=Scope.REQUEST)
    if contract:
        provider.provide(Tokens, provides=Verifier)
    else:
        provider.provide(Tokens)
    provider.provide(Policy)
    container = make_async_container(provider)
    app = Litestar(route_handlers=[reports], exception_handlers=error_handlers())
    setup_dishka(container, app)
    async with AsyncTestClient(app=app) as client:
        assert (await client.get("/reports")).status_code == 401
        for token, status in [("reader", 200), ("guest", 403)]:
            response = await client.get("/reports", headers={"Authorization": f"Bearer {token}"})
            assert response.status_code == status
    await container.close()
