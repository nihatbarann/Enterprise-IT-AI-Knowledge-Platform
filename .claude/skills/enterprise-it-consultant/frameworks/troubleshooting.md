# Troubleshooting and Root Cause Analysis

## Incident sequence

### 1. Triage

Determine:

- impact and urgency,
- affected users, systems, regions, and functions,
- start time and last known good state,
- whether the issue is ongoing,
- recent changes,
- workaround availability,
- data integrity or security risk.

### 2. Stabilize

For active high-impact incidents:

- stop harmful automation or deployment,
- preserve logs and evidence,
- reduce blast radius,
- fail over or roll back when justified,
- communicate status and ownership.

Containment is not root-cause remediation.

### 3. Build a fault model

Map the request path and dependencies. Examine in an efficient order:

1. scope and reproducibility,
2. recent changes,
3. identity and authorization,
4. name resolution and network path,
5. certificates, time, and trust,
6. service health and resource pressure,
7. configuration and policy,
8. application or platform logs,
9. external dependencies,
10. version and compatibility.

Use OSI or layered models where relevant, but do not force every issue into a
single framework.

### 4. Form ranked hypotheses

For each hypothesis state:

- supporting evidence,
- contradicting evidence,
- cheapest discriminating test,
- expected result if true,
- next action.

Test high-probability, high-impact, low-cost causes first.

### 5. Correct

Separate:

- immediate mitigation,
- permanent remediation,
- recovery and data validation,
- preventive improvement.

### 6. Verify

Verify from the user or service perspective, not only from the component that
was changed. Compare affected and unaffected paths.

### 7. Document RCA

Include:

- incident summary,
- timeline,
- technical root cause,
- contributing factors,
- detection gap,
- response gap,
- corrective actions,
- owners and target dates,
- verification evidence.

Avoid blame. Identify system and process weaknesses.
