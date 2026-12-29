<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Litestar">
  </picture>
  <h1>Papilio Litestar</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Configure Litestar controllers, request guards, responses, error mapping and optional telemetry.

Connect controller methods to Litestar routing. Response contracts live in Papilio HTTP and authentication callbacks belong to the application.

Import `AuthStore`, `Perm`, `Verifier` and `Authorizer` from [`papilio_http.auth`](https://github.com/PapilioAPI/papilio-http/blob/main/docs/auth.md). Your application supplies the identity and access rules.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" .
```

Git installs the related packages from their main branches. Pin each reference to a commit for reproducible builds.

## Example

```python
from papilio_litestar import Litestar, get

@get("/books")
async def books() -> list[str]:
    return ["A Tale of Two Cities"]

app = Litestar(route_handlers=[books])
```

## Optional features

`dishka`, `cursor`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cli`, `telemetry`

Example installation

```sh
python -m pip install "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" ".[dishka]"
```

## Related packages

[`papilio-http`](https://github.com/PapilioAPI/papilio-http) · [`papilio-fastapi`](https://github.com/PapilioAPI/papilio-fastapi) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-litestar/issues)
