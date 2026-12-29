<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Litestar">
  </picture>
  <h1>Papilio Litestar</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

کنترلرهای Litestar، بررسی درخواست، مدیریت پاسخ و خطا و پشتیبانی اختیاری از تله‌متری.

متدهای کنترلر را روی روتر Litestar ثبت کنید. قرارداد پاسخ در Papilio HTTP قرار دارد و تشخیص هویت را برنامه تعیین می‌کند.

کلاس‌های `AuthStore`، `Perm`، `Verifier` و `Authorizer` را از [`papilio_http.auth`](https://github.com/PapilioAPI/papilio-http/blob/main/docs/auth.md) بگیرید. برنامهٔ شما هویت و قواعد دسترسی را تعیین می‌کند.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" .
```

وابستگی‌های خانواده از شاخهٔ اصلی دریافت می‌شوند. برای نصب تکرارپذیر، شناسهٔ کامیت را جایگزین `main` کنید.

## نمونه

```python
from papilio_litestar import Litestar, get

@get("/books")
async def books() -> list[str]:
    return ["A Tale of Two Cities"]

app = Litestar(route_handlers=[books])
```

## امکانات اختیاری

`dishka`, `cursor`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cli`, `telemetry`

نمونهٔ نصب

```sh
python -m pip install "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" ".[dishka]"
```

## بسته‌های مرتبط

[`papilio-http`](https://github.com/PapilioAPI/papilio-http) · [`papilio-fastapi`](https://github.com/PapilioAPI/papilio-fastapi) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-litestar/issues)
