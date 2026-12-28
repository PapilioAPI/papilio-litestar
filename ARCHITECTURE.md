# Papilio Litestar architecture

Configure Litestar controllers, request guards, responses, error mapping and optional telemetry.

## Usage boundary

Connect controller methods to Litestar routing. Response contracts live in Papilio HTTP and authentication callbacks belong to the application.

## Package boundary

The repository builds `papilio_litestar` from the directory of the same name at the repository root. Start at [the public API](papilio_litestar/__init__.py).

The package groups its public code under `conditional`, `errors`, `files`, `inputs`, `lifecycle`, `middleware`, `pagination`, `responses`, `security`, `telemetry`, `testing`.

## Family dependencies

```mermaid
graph LR
    papilio-litestar --> papilio-auth
    papilio-litestar --> papilio-http

```

## Import migration

This project owns the `litestar` functionality extracted from `papilio-api`. Import it through `papilio_litestar`. [See usage](docs/README.md).
