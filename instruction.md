# Access log summary report

An Apache-style access log is available at `/app/access.log` (your working directory is `/app`).

Parse the log and write a JSON summary report to `/app/report.json`.

## Output format

`/app/report.json` must be a single JSON object with these keys:

- `total_requests` (integer): the number of non-empty request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses. The client IP is the first whitespace-separated field of each line.
- `top_path` (string): the request path that appears most often. The path is the second token inside the quoted request line, e.g. `/index.html` from `"GET /index.html HTTP/1.1"`.

Example (illustrative values, not the answer):

```json
{"total_requests": 10, "unique_ips": 4, "top_path": "/index.html"}
```

## Success criteria

1. A file exists at `/app/report.json` and contains valid JSON (a single object).
2. `total_requests` equals the number of non-empty request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log.
