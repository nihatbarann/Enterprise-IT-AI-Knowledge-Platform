# Domain Dependency Graph

Use this graph to route cross-domain requests.

```mermaid
graph TD
  Linux --> Containers
  Linux --> Kubernetes
  Networking --> Kubernetes
  Networking --> Cloud
  Identity --> Microsoft
  Identity --> Cloud
  Identity --> Security
  Git --> CICD
  CICD --> Containers
  CICD --> Kubernetes
  IaC --> Cloud
  IaC --> Kubernetes
  Kubernetes --> Observability
  Cloud --> FinOps
  Security --> AllDomains[All Domains]
  Observability --> SRE
  AI --> Security
  AI --> Observability
  PlatformEngineering --> Git
  PlatformEngineering --> CICD
  PlatformEngineering --> Kubernetes
```

## Routing examples

- Pod OOMKilled: Kubernetes + Containers + Linux + Observability
- Exchange Online mail failure: Microsoft + Networking + Security
- Terraform Azure deployment failure: IaC + Azure + Identity + Networking
- GitOps drift: Platform Engineering + Git + Kubernetes + Security
- Cloud cost spike: Cloud provider + FinOps + Observability + IaC
