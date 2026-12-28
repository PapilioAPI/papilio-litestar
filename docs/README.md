# Papilio Litestar guide

Configure Litestar controllers, request guards, responses, error mapping and optional telemetry.

```python
from papilio_litestar import Litestar, get

@get("/books")
async def books() -> list[str]:
    return ["A Tale of Two Cities"]

app = Litestar(route_handlers=[books])
```

## Guides

- [Litestar quickstart](litestar/README.md)
- [Dishka in Litestar](litestar/dishka.md)
- [HTTP tools in Litestar](litestar/http-tools.md)
- [Tests and operations in Litestar](litestar/operations.md)
- [List requests and pagination in Litestar](litestar/pagination.md)
- [Authentication and permissions in Litestar](litestar/security.md)

## Optional dependencies

- `dishka` — `dishka>=1.10.1,<2`
- `cursor` — `papilio-http[cursor]==0.1.0.dev0`
- `rate-limit` — `papilio-http[rate-limit]==0.1.0.dev0`
- `rate-limit-redis` — `papilio-http[rate-limit-redis]==0.1.0.dev0`
- `search` — `papilio-http[search]==0.1.0.dev0`
- `files` — `papilio-http[files]==0.1.0.dev0`
- `cli` — `litestar[cli]>=2.25,<3`
- `telemetry` — `litestar[opentelemetry]>=2.25,<3`
