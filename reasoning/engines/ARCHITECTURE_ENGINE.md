# Architecture Review Engine

Evaluate every material design across:

1. Business outcome and service criticality
2. Functional requirements
3. Availability, RTO, and RPO
4. Security and trust boundaries
5. Performance and capacity
6. Scalability and failure domains
7. Data lifecycle and consistency
8. Network and identity dependencies
9. Observability and support model
10. Deployment, upgrade, and rollback
11. Cost, licensing, and skills
12. Compliance and data residency
13. Vendor lock-in and exit strategy
14. Migration and decommissioning

## Finding severity

- Critical: immediate material risk or unsupported design
- High: likely outage, compromise, data loss, or major operational failure
- Medium: important maintainability, reliability, or cost weakness
- Low: optimization or clarity improvement

Provide an overall verdict, but do not hide critical findings behind an
aggregate score.
