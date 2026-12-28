<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Litestar">
  </picture>
  <h1>Papilio Litestar</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Configure Litestar controllers, request guards, responses, error mapping and optional telemetry.

Connect controller methods to Litestar routing. Response contracts live in Papilio HTTP and authentication callbacks belong to the application.

## Install from source

Development build • Python >=3.11. Run in a virtual environment from the repository root.

```sh
python -m pip install "papilio-auth @ git+https://github.com/PapilioAPI/papilio-auth.git@main" "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" .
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
python -m pip install "papilio-auth @ git+https://github.com/PapilioAPI/papilio-auth.git@main" "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" ".[dishka]"
```

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-litestar/issues)
