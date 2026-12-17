# Lab 6 — PromQL Queries

All queries filter by `student="alienmasterr"` and aggregate across both `copy` instances (`0` and `1`) using `sum by (...)` so per-process counters are not read twice as independent series.

## 1. Error rate by environment

Rate of HTTP 5xx responses per second in each environment (`integration` vs `prod`):

```promql
sum by (env) (rate(app_errors_total{student="alienmasterr"}[5m]))
```

As a proportion of total requests (SLO error ratio):

```promql
sum by (env) (rate(app_errors_total{student="alienmasterr"}[5m]))
  / sum by (env) (rate(app_requests_total{student="alienmasterr"}[5m]))
```

**Observed answer (`https://grizik.tech/obs/vmui/`):**
_Pending live deployment to `main` (wait ~75s after deploy for the 30s scrape interval + 30s `-search.latencyOffset`)._

---

## 2. p95 latency by environment

95th percentile request latency (in seconds) across all routes, aggregated over `copy` and `route` before computing the quantile:

```promql
histogram_quantile(
  0.95,
  sum by (le, env) (rate(app_request_seconds_bucket{student="alienmasterr"}[5m]))
)
```

**Observed answer (`https://grizik.tech/obs/vmui/`):**
after deployment to main

---

## 3. Question where `integration` and `prod` answer differently

**Question:** How does request rate by route differ between `integration` and `prod`?

```promql
sum by (env, route) (rate(app_requests_total{student="alienmasterr"}[5m]))
```

`integration` sees traffic from smoke checks, manual test requests, and occasional intentional error/404 probes across routes (`/cats`, `/visits`, `/whoami`, `unmatched`), whereas `prod` primarily serves periodic scrapes (`/metrics`) and post-promotion readiness/health checks (`/ready`, `/whoami`).

**Observed answer (`https://grizik.tech/obs/vmui/`):**
after deployment to main h