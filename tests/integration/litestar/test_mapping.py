import pytest

from papilio_api.errors import ConflictError, NotFoundError
from papilio_api.litestar import Controller, Litestar, error_handlers, get
from papilio_api.litestar.testing import AsyncTestClient


class Missing(Exception):
    code = "missing"


class Reports(Controller):
    path = "/reports"
    failures = (403,)
    error_handlers = {(Missing, KeyError): NotFoundError}

    @get("")
    async def read(self) -> str:
        raise Missing("private")

    @get("/other", error_handlers={Missing: ConflictError, KeyError: ConflictError})
    async def other(self) -> str:
        raise Missing()


@pytest.mark.anyio
async def test_error_mapping() -> None:
    app = Litestar(route_handlers=[Reports], exception_handlers=error_handlers())
    async with AsyncTestClient(app=app) as client:
        read = await client.get("/reports")
        other = await client.get("/reports/other")
        schema = await client.get("/schema/openapi.json")
    assert read.status_code == 404
    assert "private" not in read.text
    assert read.json()["error"]["code"] == "missing"
    assert other.status_code == 409
    codes = schema.json()["paths"]["/reports/other"]["get"]["responses"]
    assert "403" in codes and "409" in codes and "404" not in codes
