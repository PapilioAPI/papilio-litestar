from typing import Annotated, TypeAlias

from litestar.params import QueryParameter
from papilio_http.val.constraints.limits import MAX_PER_PAGE

PageNumber: TypeAlias = Annotated[int, QueryParameter(ge=1)]
PerPage: TypeAlias = Annotated[int, QueryParameter(ge=1, le=MAX_PER_PAGE)]
