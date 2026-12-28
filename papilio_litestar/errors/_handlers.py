from collections.abc import Callable, Mapping

from litestar.datastructures import State
from litestar.exceptions import ValidationException
from papilio_http.errors import BadRequestError, HTTPError
from papilio_http.responses import Error

from .._native import Request, Response
from ._validation import validation_issues

_Request = Request[object, object, State]
_HTTPError = HTTPError[Mapping[str, object] | None]
_Handler = (
    Callable[[_Request, _HTTPError], Response[Error]]
    | Callable[[_Request, ValidationException], Response[Error]]
)


def handle_problem(_request: _Request, error: _HTTPError) -> Response[Error]:
    problem = error.to_problem()
    return Response(
        problem,
        status_code=error.status_code.value,
        headers=error.headers,
        media_type="application/problem+json",
    )


def _handle_validation(_request: _Request, error: ValidationException) -> Response[Error]:
    problem = BadRequestError("One or more request fields are invalid.", code="invalid_input")
    content = problem.to_problem()
    content["status"] = error.status_code
    content["errors"] = validation_issues(error.extra) if isinstance(error.extra, list) else []
    return Response(
        content,
        status_code=error.status_code,
        headers=error.headers,
        media_type="application/problem+json",
    )


def problem_handlers(*, validation: bool = False) -> dict[int | type[Exception], _Handler]:
    """Return Litestar exception handlers for Papilio errors and optional validation."""
    handlers: dict[int | type[Exception], _Handler] = {HTTPError: handle_problem}
    if validation:
        handlers[ValidationException] = _handle_validation
    return handlers
