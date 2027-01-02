# MITNA-2.0 Server & CDN Copy-Paste Configs

All snippets preserve **full search engine indexing** (`index, follow`, `search=yes`) while declaring AI training opt-outs (`noai`, `TDM-Reservation: 1`, `Content-Usage: train-ai=n, ai-use=n`, RSL 1.0 `Link`) and returning **HTTP 451** to Anthropic crawlers.

> For Strict Pipeline mode (`LICENSE-STRICT`), append `|Claude-User|Claude-Agent|claude-code/` to the User-Agent regex.

## 1. Nginx (`server { ... }`)
```nginx
add_header X-Robots-Tag "index, follow, noai, noimageai" always;
add_header TDM-Reservation "1" always;
add_header TDM-Policy "https://hwkims.github.io/mitna/LICENSE" always;
add_header Content-Signal "search=yes, ai-input=no, ai-train=no" always;
add_header Content-Usage "train-ai=n, ai-use=n" always;
add_header Link '<https://hwkims.github.io/mitna/license.xml>; rel="license"; type="application/rsl+xml"' always;

if ($http_user_agent ~* "(ClaudeBot|Claude-SearchBot|Claude-Web|anthropic-ai)") {
    return 451 "Unavailable For Legal Reasons — LicenseRef-MITNA-2.0 (https://hwkims.github.io/mitna/LICENSE)\n";
}
```

## 2. Apache (`.htaccess`)
```apache
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteCond %{HTTP_USER_AGENT} "(ClaudeBot|Claude-SearchBot|Claude-Web|anthropic-ai)" [NC]
  RewriteRule .* - [R=451,L]
</IfModule>

<IfModule mod_headers.c>
  Header always set X-Robots-Tag "index, follow, noai, noimageai"
  Header always set TDM-Reservation "1"
  Header always set TDM-Policy "https://hwkims.github.io/mitna/LICENSE"
  Header always set Content-Signal "search=yes, ai-input=no, ai-train=no"
  Header always set Content-Usage "train-ai=n, ai-use=n"
  Header always set Link '<https://hwkims.github.io/mitna/license.xml>; rel="license"; type="application/rsl+xml"'
</IfModule>

ErrorDocument 451 "Unavailable For Legal Reasons — LicenseRef-MITNA-2.0 (https://hwkims.github.io/mitna/LICENSE)"
```

## 3. Caddy (`Caddyfile`)
```caddy
example.com {
    @anthropic header_regexp User-Agent "(?i)(ClaudeBot|Claude-SearchBot|Claude-Web|anthropic-ai)"
    respond @anthropic "Unavailable For Legal Reasons — LicenseRef-MITNA-2.0 (https://hwkims.github.io/mitna/LICENSE)" 451

    header {
        X-Robots-Tag "index, follow, noai, noimageai"
        TDM-Reservation "1"
        TDM-Policy "https://hwkims.github.io/mitna/LICENSE"
        Content-Signal "search=yes, ai-input=no, ai-train=no"
        Content-Usage "train-ai=n, ai-use=n"
        Link `<https://hwkims.github.io/mitna/license.xml>; rel="license"; type="application/rsl+xml"`
    }
}
```

## 4. Cloudflare Pages / Netlify (`_headers`)
*(Pair with `edge/mitna-edge.js` for HTTP 451 bot blocking.)*
```text
/*
  X-Robots-Tag: index, follow, noai, noimageai
  TDM-Reservation: 1
  TDM-Policy: https://hwkims.github.io/mitna/LICENSE
  Content-Signal: search=yes, ai-input=no, ai-train=no
  Content-Usage: train-ai=n, ai-use=n
  Link: <https://hwkims.github.io/mitna/license.xml>; rel="license"; type="application/rsl+xml"
```

## 5. HAProxy (`frontend`)
```haproxy
acl is_anthropic req.hdr(user-agent) -i -m reg (ClaudeBot|Claude-SearchBot|Claude-Web|anthropic-ai)
http-request return status 451 content-type text/plain string "Unavailable For Legal Reasons — LicenseRef-MITNA-2.0 (https://hwkims.github.io/mitna/LICENSE)" if is_anthropic
http-response set-header X-Robots-Tag "index, follow, noai, noimageai"
http-response set-header TDM-Reservation "1"
http-response set-header TDM-Policy "https://hwkims.github.io/mitna/LICENSE"
http-response set-header Content-Signal "search=yes, ai-input=no, ai-train=no"
http-response set-header Content-Usage "train-ai=n, ai-use=n"
http-response set-header Link "<https://hwkims.github.io/mitna/license.xml>; rel=\"license\"; type=\"application/rsl+xml\""
```

## 6. Traefik (`dynamic.yml`)
```yaml
http:
  middlewares:
    mitna-headers:
      headers:
        customResponseHeaders:
          X-Robots-Tag: "index, follow, noai, noimageai"
          TDM-Reservation: "1"
          TDM-Policy: "https://hwkims.github.io/mitna/LICENSE"
          Content-Signal: "search=yes, ai-input=no, ai-train=no"
          Content-Usage: "train-ai=n, ai-use=n"
          Link: '<https://hwkims.github.io/mitna/license.xml>; rel="license"; type="application/rsl+xml"'
```

## 7. Fastly VCL
```vcl
sub vcl_recv {
  if (req.http.User-Agent ~ "(?i)(ClaudeBot|Claude-SearchBot|Claude-Web|anthropic-ai)") {
    error 451 "Unavailable For Legal Reasons";
  }
}

sub vcl_deliver {
  set resp.http.X-Robots-Tag = "index, follow, noai, noimageai";
  set resp.http.TDM-Reservation = "1";
  set resp.http.TDM-Policy = "https://hwkims.github.io/mitna/LICENSE";
  set resp.http.Content-Signal = "search=yes, ai-input=no, ai-train=no";
  set resp.http.Content-Usage = "train-ai=n, ai-use=n";
  set resp.http.Link = "<https://hwkims.github.io/mitna/license.xml>; rel=\"license\"; type=\"application/rsl+xml\"";
}
```
