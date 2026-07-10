# Phase 2 — Core Infrastructure Domains

Phase 2 adds four independent Claude Skills:

1. `linux-enterprise`
2. `microsoft-enterprise`
3. `enterprise-networking`
4. `virtualization-platforms`

Each domain includes:

- specialist identity,
- domain-specific thinking model,
- enterprise architecture guidance,
- troubleshooting framework,
- professor mode,
- best practices,
- playbook catalog,
- labs,
- learning roadmap,
- official source policy.

The modules deliberately emphasize reasoning, diagnosis, production operations,
and teaching methodology rather than copying vendor documentation.

## Invocation examples

```text
/linux-enterprise Nginx servisi başlamıyor, root cause analizi yap.
/microsoft-enterprise Exchange Online dış mail akışını analiz et.
/enterprise-networking Bu paket yakalamasını TCP seviyesinde açıkla.
/virtualization-platforms VMware cluster kapasite planı hazırla.
```

## Repository model

The repository is additive:

- Phase 1 supplies shared behavior and quality standards.
- Phase 2 supplies domain reasoning and operational playbooks.
- Future phases will add containers, Kubernetes, DevOps, cloud, security,
  observability, SRE, platform engineering, and AI for IT.
