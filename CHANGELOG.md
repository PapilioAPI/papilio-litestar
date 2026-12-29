# Changelog

## 0.0.2

- `authenticate()` resolves the shared `papilio_http.auth.Verifier` service from Dishka. Pass a concrete verifier class to use a custom binding as before.

## 0.0.1

- Use `papilio_http.auth` for shared identity and permission contracts.

Configure Litestar controllers, request guards, responses, error mapping and optional telemetry.
