// SPDX-License-Identifier: LicenseRef-MITNA-2.0
// MITNA-2.0 Universal Edge & Backend Middleware (Zero Dependencies)
// Works with: Cloudflare Workers/Pages, Vercel Edge, Netlify Edge, Next.js, Express, Hono.
// Search engines (Googlebot, Bingbot, Yeti, DuckDuckBot) are NEVER blocked.

export const LICENSE_URL = "https://hwkims.github.io/mitna/LICENSE";
export const RSL_URL = "https://hwkims.github.io/mitna/license.xml";

export const BALANCED_UA_RE = /ClaudeBot|Claude-SearchBot|Claude-Web|anthropic-ai/i;
export const STRICT_UA_RE = /ClaudeBot|Claude-SearchBot|Claude-User|Claude-Agent|Claude-Web|anthropic-ai|claude-code\//i;

export const MITNA_HEADERS = Object.freeze({
  "X-Robots-Tag": "index, follow, noai, noimageai",
  "TDM-Reservation": "1",
  "TDM-Policy": LICENSE_URL,
  "Content-Signal": "search=yes, ai-input=no, ai-train=no",
  "Content-Usage": "train-ai=n, ai-use=n",
  "Link": `<${RSL_URL}>; rel="license"; type="application/rsl+xml"`,
});

export const BLOCK_BODY =
  `Unavailable For Legal Reasons — LicenseRef-MITNA-2.0 (${LICENSE_URL})\n`;

export function isBlockedUserAgent(ua = "", { strict = false } = {}) {
  return (strict ? STRICT_UA_RE : BALANCED_UA_RE).test(String(ua || ""));
}

export function blockedResponse() {
  return new Response(BLOCK_BODY, {
    status: 451,
    headers: {
      "Content-Type": "text/plain; charset=utf-8",
      ...MITNA_HEADERS,
    },
  });
}

export function applyHeaders(headers) {
  for (const [k, v] of Object.entries(MITNA_HEADERS)) {
    headers.set(k, v);
  }
}

// 1) Cloudflare Pages / Workers (onRequest or fetch wrapper)
export async function cloudflareMiddleware(context, { strict = false } = {}) {
  const ua = context.request.headers.get("user-agent") || "";
  const isStrict = strict || context.env?.MITNA_MODE === "strict";
  if (isBlockedUserAgent(ua, { strict: isStrict })) return blockedResponse();
  const res = await context.next();
  const out = new Response(res.body, res);
  applyHeaders(out.headers);
  return out;
}

// 2) Fetch API / Vercel Edge / Netlify Edge / Next.js Middleware
export async function edgeMiddleware(request, next, { strict = false } = {}) {
  const ua = request.headers.get("user-agent") || "";
  if (isBlockedUserAgent(ua, { strict })) return blockedResponse();
  const res = next ? await next() : new Response(null, { status: 200 });
  const out = new Response(res.body, res);
  applyHeaders(out.headers);
  return out;
}

// 3) Express / Connect / Node HTTP Middleware
export function expressMiddleware({ strict = false } = {}) {
  return (req, res, next) => {
    for (const [k, v] of Object.entries(MITNA_HEADERS)) res.setHeader(k, v);
    if (isBlockedUserAgent(req.headers?.["user-agent"], { strict })) {
      res.statusCode = 451;
      res.setHeader("Content-Type", "text/plain; charset=utf-8");
      res.end(BLOCK_BODY);
      return;
    }
    next();
  };
}

// 4) Hono Middleware
export function honoMiddleware({ strict = false } = {}) {
  return async (c, next) => {
    if (isBlockedUserAgent(c.req.header("user-agent"), { strict })) {
      return blockedResponse();
    }
    await next();
    for (const [k, v] of Object.entries(MITNA_HEADERS)) c.header(k, v);
  };
}
