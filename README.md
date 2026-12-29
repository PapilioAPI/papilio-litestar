<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Litestar">
  </picture>
  <h1>Papilio Litestar</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-litestar/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.2" src="https://img.shields.io/badge/version-0.0.2-2458B8"></a>
    <a href="https://pypi.org/project/papilio-litestar/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-litestar?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-litestar/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-litestar/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-litestar/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-litestar/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-litestar/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-litestar/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-litestar/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-litestar/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Configure Litestar controllers, request guards, responses, error mapping and optional telemetry.

Connect controller methods to Litestar routing. Response contracts live in Papilio HTTP and authentication callbacks belong to the application.

Import `AuthStore`, `Perm`, `Verifier` and `Authorizer` from [`papilio_http.auth`](https://github.com/PapilioAPI/papilio-http/blob/main/docs/auth.md). Your application supplies the identity and access rules.

## Installation

```sh
python -m pip install papilio-litestar uvicorn
```

## Quickstart

Save the module as app.py and run uvicorn app:app. A GET request to /books returns one book title.

```python
from papilio_litestar import Litestar, get

@get("/books")
async def books() -> list[str]:
    return ["A Tale of Two Cities"]

app = Litestar(route_handlers=[books])
```

## Optional features

`dishka`, `cursor`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cli`, `telemetry`

```sh
python -m pip install "papilio-litestar[dishka]"
```

## Guides

- [Litestar quickstart](https://github.com/PapilioAPI/papilio-litestar/blob/main/docs/litestar/README.md)
- [Dishka in Litestar](https://github.com/PapilioAPI/papilio-litestar/blob/main/docs/litestar/dishka.md)
- [HTTP tools in Litestar](https://github.com/PapilioAPI/papilio-litestar/blob/main/docs/litestar/http-tools.md)
- [Tests and operations in Litestar](https://github.com/PapilioAPI/papilio-litestar/blob/main/docs/litestar/operations.md)
- [List requests and pagination in Litestar](https://github.com/PapilioAPI/papilio-litestar/blob/main/docs/litestar/pagination.md)

## Related packages

[`papilio-http`](https://github.com/PapilioAPI/papilio-http) · [`papilio-fastapi`](https://github.com/PapilioAPI/papilio-fastapi) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-litestar/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-litestar/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-litestar/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-litestar/blob/main/SECURITY.md)
