from enum import Enum

import pytest
from litestar.connection import ASGIConnection
from litestar.datastructures import State
from litestar.handlers import BaseRouteHandler

from papilio_api.auth import AuthStore
from papilio_api.litestar import Controller, Litestar, error_handlers, get
from papilio_api.litestar.testing import AsyncTestClient
from papilio_api.perms import Perm


class Action(Enum):
    export = "export"


@pytest.mark.anyio
async def test_protection() -> None:
    store = AuthStore()
    calls: list[str] = []

    @store.authenticate
    async def current(
        request: ASGIConnection[BaseRouteHandler, object, object, State],
    ) -> str | None:
        calls.append("identity")
        return request.headers.get("x-user")

    @store.authorize(Perm)
    async def read(
        request: ASGIConnection[BaseRouteHandler, object, object, State],
        user: str,
        scope: str,
        permission: Perm,
    ) -> bool:
        calls.append(scope)
        return permission == Perm.read and user != "blocked"

    @store.authorize(Action)
    async def export(
        request: ASGIConnection[BaseRouteHandler, object, object, State],
        user: str,
        scope: str,
        permission: Action,
    ) -> bool:
        calls.append(permission.value)
        return user == "admin"

    class Reports(Controller):
        auth_store = store
        path = "/reports"
        scope = "reports"
        perms = Perm.read

        @get("/export", perms=Action.export)
        async def report(self) -> str:
            return "ok"

    class Public(Controller):
        path = "/public"

        @get("")
        async def health(self) -> str:
            return "ok"

    app = Litestar(route_handlers=[Reports, Public], exception_handlers=error_handlers())
    async with AsyncTestClient(app=app) as client:
        response = await client.get("/public")
        assert response.status_code == 200 and not calls
        response = await client.get("/reports/export")
        assert response.status_code == 401
        response = await client.get("/reports/export", headers={"x-user": "blocked"})
        assert response.status_code == 403
        response = await client.get("/reports/export", headers={"x-user": "reader"})
        assert response.status_code == 403
        calls.clear()
        response = await client.get("/reports/export", headers={"x-user": "admin"})
        assert response.status_code == 200
        assert calls == ["identity", "reports", "export"]
