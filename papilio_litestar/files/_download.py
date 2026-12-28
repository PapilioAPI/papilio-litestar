from collections.abc import AsyncIterable

from litestar.response import Stream
from papilio_http.transport.download import download_headers


def download(
    chunks: AsyncIterable[bytes],
    *,
    filename: str,
    media_type: str = "application/octet-stream",
    size: int | None = None,
    inline: bool = False,
) -> Stream:
    """Stream bytes using a safe Content-Disposition and an optional known size."""
    headers = download_headers(filename, size, inline)
    return Stream(chunks, media_type=media_type, headers=headers)
