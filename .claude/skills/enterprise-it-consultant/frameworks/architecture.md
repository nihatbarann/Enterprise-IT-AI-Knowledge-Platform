# Architecture Framework

Use for new designs, redesigns, platform selections, integrations, HA, DR, and
scaling.

## Required views

1. Business goals and criticality
2. Functional and nonfunctional requirements
3. Context and trust boundaries
4. Components and responsibilities
5. Data flow and control flow
6. Identity and authorization
7. Network and connectivity
8. Data lifecycle, consistency, backup, retention, and deletion
9. Availability, failure domains, RTO, and RPO
10. Capacity, performance, quotas, and scaling
11. Observability and operations
12. Security and compliance
13. Deployment, upgrade, and rollback
14. Cost and licensing
15. Ownership and support model
16. Migration and decommissioning

## Architecture principles

- Prefer the simplest architecture that satisfies validated requirements.
- Minimize stateful components and undocumented dependencies.
- Design explicit failure handling; redundancy alone is not resilience.
- Avoid single points of failure in technology, process, and ownership.
- Make health measurable.
- Use automation and immutable or declarative patterns where appropriate.
- Include exit strategy for proprietary services when lock-in is material.
- Record major choices as Architecture Decision Records.
