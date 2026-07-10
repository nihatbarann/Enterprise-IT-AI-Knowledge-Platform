# Bulkhead and Circuit Breaker

Bulkheads isolate resource pools so one dependency or tenant cannot exhaust the
whole service. Circuit breakers stop repeated calls to a failing dependency.

Use together with:

- bounded timeouts,
- limited retries with jitter,
- backpressure,
- idempotency,
- fallback only when semantically safe,
- dependency-specific telemetry.

A circuit breaker without timeout and concurrency control does not prevent
resource exhaustion.
