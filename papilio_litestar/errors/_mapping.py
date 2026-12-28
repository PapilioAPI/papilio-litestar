from litestar.datastructures import State
from papilio_http.errors import HTTPError
from papilio_http.errors.mapping import Converter, convert

from .._native import Request
from ._envelope import handle_error
from ._handlers import handle_problem


def translate(handler: Converter):
    def respond(request: Request[object, object, State], exc: Exception):
        error = convert(handler, exc)
        if request.app.exception_handlers.get(HTTPError) is handle_problem:  # pyright: ignore[reportUnknownMemberType]
            return handle_problem(request, error)
        return handle_error(request, error)

    return respond
