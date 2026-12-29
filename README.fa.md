<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Litestar">
  </picture>
  <h1>Papilio Litestar</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-litestar/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-litestar/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-litestar?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-litestar/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-litestar/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-litestar/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-litestar/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-litestar/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-litestar/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-litestar/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-litestar/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

کنترلرهای Litestar، بررسی درخواست، مدیریت پاسخ و خطا و پشتیبانی اختیاری از تله‌متری.

متدهای کنترلر را روی روتر Litestar ثبت کنید. قرارداد پاسخ در Papilio HTTP قرار دارد و تشخیص هویت را برنامه تعیین می‌کند.

کلاس‌های `AuthStore`، `Perm`، `Verifier` و `Authorizer` را از [`papilio_http.auth`](https://github.com/PapilioAPI/papilio-http/blob/main/docs/auth.md) بگیرید. برنامهٔ شما هویت و قواعد دسترسی را تعیین می‌کند.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-litestar uvicorn
```

</div>

## نمونهٔ استفاده

ماژول را در app.py ذخیره و با دستور uvicorn app:app اجرا کنید. درخواست GET روی /books نام یک کتاب را برمی‌گرداند.

<div dir="ltr">

```python
from papilio_litestar import Litestar, get

@get("/books")
async def books() -> list[str]:
    return ["A Tale of Two Cities"]

app = Litestar(route_handlers=[books])
```

</div>

## امکانات اختیاری

`dishka`, `cursor`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cli`, `telemetry`

<div dir="ltr">

```sh
python -m pip install "papilio-litestar[dishka]"
```

</div>

## راهنماهای کاربردی

- [Litestar quickstart](https://github.com/PapilioAPI/papilio-litestar/blob/main/docs/litestar/README.md)
- [Dishka in Litestar](https://github.com/PapilioAPI/papilio-litestar/blob/main/docs/litestar/dishka.md)
- [HTTP tools in Litestar](https://github.com/PapilioAPI/papilio-litestar/blob/main/docs/litestar/http-tools.md)
- [Tests and operations in Litestar](https://github.com/PapilioAPI/papilio-litestar/blob/main/docs/litestar/operations.md)
- [List requests and pagination in Litestar](https://github.com/PapilioAPI/papilio-litestar/blob/main/docs/litestar/pagination.md)

## بسته‌های مرتبط

[`papilio-http`](https://github.com/PapilioAPI/papilio-http) · [`papilio-fastapi`](https://github.com/PapilioAPI/papilio-fastapi) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-litestar/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-litestar/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-litestar/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-litestar/blob/main/SECURITY.md)

</div>
