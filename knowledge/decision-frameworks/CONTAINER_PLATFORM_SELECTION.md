# Container Platform Selection

## Candidates

- Docker Compose or equivalent single-host orchestration
- Managed container service
- Kubernetes
- OpenShift
- Serverless container platform

## Mandatory questions

- How many services and teams?
- Is multi-host high availability required?
- Is independent scaling required?
- Are stateful workloads involved?
- What security/compliance controls are mandatory?
- Who owns 24x7 operations?
- Is portability a real requirement?
- What is the deployment frequency and change risk?

## Decision guidance

Choose the simplest platform that satisfies validated requirements.

- Compose: small, controlled, single-host or development workloads.
- Managed container service: teams needing orchestration without Kubernetes
  operational depth.
- Kubernetes: many workloads/teams needing a programmable platform and having
  mature platform operations.
- OpenShift: Kubernetes requirements plus enterprise distribution, integrated
  controls, and vendor support.
- Serverless containers: event/request-driven workloads where platform limits
  are acceptable.

Kubernetes is not the default merely because containers are used.
