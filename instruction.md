# Access Log Report

There is an Apache-style access log at `/app/access.log`. Analyze the traffic
and write a small JSON summary report.

## What to compute

1. **`total_requests`** — the number of non-empty lines in `/app/access.log`.
2. **`unique_ips`** — the number of distinct client IP addresses. The IP is the
   first whitespace-separated field on each line.
3. **`top_path`** — the request path (e.g. `/index.html`) that occurs most
   often across all `GET`/`POST`/`PUT`/`DELETE`/`HEAD`/`PATCH` request lines.

## Output

Write the result to `/app/report.json` as a single JSON object with exactly
these three keys:

```json
{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}
```

(The values above are illustrative — compute them from the actual log file.)

## Success criteria

Your solution is correct if and only if:

1. `/app/report.json` exists and contains valid JSON.
2. `total_requests` matches the number of non-empty lines in `/app/access.log`.
3. `unique_ips` matches the number of distinct client IP addresses in the log.
4. `top_path` matches the most frequently requested path in the log.
