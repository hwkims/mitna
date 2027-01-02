"""MITNA-2.0 Universal Python Middleware (FastAPI/Starlette ASGI & Django).
SPDX-License-Identifier: LicenseRef-MITNA-2.0
Search engines are fully allowed; Anthropic crawlers receive HTTP 451.
"""
import re

LICENSE_URL = "https://hwkims.github.io/mitna/LICENSE"
RSL_URL = "https://hwkims.github.io/mitna/license.xml"

BALANCED_UA_RE = re.compile(r"ClaudeBot|Claude-SearchBot|Claude-Web|anthropic-ai", re.I)
STRICT_UA_RE = re.compile(
    r"ClaudeBot|Claude-SearchBot|Claude-User|Claude-Agent|Claude-Web|anthropic-ai|claude-code/", re.I
)

MITNA_HEADERS = {
    "X-Robots-Tag": "index, follow, noai, noimageai",
    "TDM-Reservation": "1",
    "TDM-Policy": LICENSE_URL,
    "Content-Signal": "search=yes, ai-input=no, ai-train=no",
    "Content-Usage": "train-ai=n, ai-use=n",
    "Link": f'<{RSL_URL}>; rel="license"; type="application/rsl+xml"',
}

BLOCK_BODY = f"Unavailable For Legal Reasons — LicenseRef-MITNA-2.0 ({LICENSE_URL})\n".encode("utf-8")


def is_blocked_ua(user_agent: str, strict: bool = False) -> bool:
    pattern = STRICT_UA_RE if strict else BALANCED_UA_RE
    return bool(pattern.search(user_agent or ""))


class MitnaASGIMiddleware:
    """Drop-in ASGI middleware for FastAPI / Starlette / Quart."""
    def __init__(self, app, strict: bool = False):
        self.app = app
        self.strict = strict

    async def __call__(self, scope, receive, send):
        if scope.get("type") != "http":
            return await self.app(scope, receive, send)
        headers = {k.lower(): v.decode("latin1") for k, v in scope.get("headers", [])}
        if is_blocked_ua(headers.get(b"user-agent", ""), strict=self.strict):
            raw_headers = [(b"content-type", b"text/plain; charset=utf-8")] + [
                (k.lower().encode(), v.encode()) for k, v in MITNA_HEADERS.items()
            ]
            await send({"type": "http.response.start", "status": 451, "headers": raw_headers})
            await send({"type": "http.response.body", "body": BLOCK_BODY})
            return

        async def send_wrapper(message):
            if message.get("type") == "http.response.start":
                hdrs = list(message.get("headers", []))
                existing = {k.lower() for k, _ in hdrs}
                for k, v in MITNA_HEADERS.items():
                    if k.lower().encode() not in existing:
                        hdrs.append((k.lower().encode(), v.encode()))
                message["headers"] = hdrs
            await send(message)

        await self.app(scope, receive, send_wrapper)


class MitnaDjangoMiddleware:
    """Drop-in Django middleware."""
    def __init__(self, get_response, strict: bool = False):
        self.get_response = get_response
        self.strict = strict

    def __call__(self, request):
        from django.http import HttpResponse
        ua = request.META.get("HTTP_USER_AGENT", "")
        if is_blocked_ua(ua, strict=self.strict):
            resp = HttpResponse(BLOCK_BODY, status=451, content_type="text/plain; charset=utf-8")
        else:
            resp = self.get_response(request)
        for k, v in MITNA_HEADERS.items():
            resp[k] = v
        return resp
