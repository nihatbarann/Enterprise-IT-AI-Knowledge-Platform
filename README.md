Dosya adı: `README.md`

````md
# Enterprise IT AI Knowledge Platform

> **Enterprise-grade AI Knowledge Platform for Claude Code**  
> A modular collection of Claude Skills, shared reasoning engines, production knowledge, and enterprise best practices for IT professionals.

---

# Overview

Enterprise IT AI Knowledge Platform is an open-source project that transforms Claude into an experienced Enterprise IT consultant capable of solving real-world infrastructure, cloud, DevOps, networking, security, and platform engineering problems.

Instead of relying on a single prompt, the project provides a structured knowledge platform consisting of:

- Domain-specific Claude Skills
- Shared reasoning engines
- Enterprise architecture patterns
- Production incident knowledge
- Troubleshooting playbooks
- Migration frameworks
- Best practices
- Learning modules
- Validation and governance

The goal is not only to answer technical questions, but to produce the same structured thinking expected from an experienced Enterprise Architect or Principal Engineer.

---

# Project Goals

The platform is designed to help Claude:

- Think like an experienced Enterprise IT Consultant
- Perform structured root cause analysis
- Design enterprise architectures
- Review infrastructure and cloud environments
- Explain technologies like a university professor
- Generate production-ready troubleshooting plans
- Recommend best practices
- Compare technologies using decision frameworks
- Produce migration strategies
- Build enterprise laboratories
- Stay organized through reusable knowledge assets

---

# Who Is This Project For?

This repository is intended for:

- System Administrators
- Linux Engineers
- Windows Server Engineers
- Microsoft 365 Administrators
- Azure Engineers
- AWS Engineers
- Google Cloud Engineers
- Kubernetes Administrators
- Docker Engineers
- DevOps Engineers
- Platform Engineers
- Site Reliability Engineers (SRE)
- Network Engineers
- Cyber Security Professionals
- Enterprise Architects
- IT Consultants
- Students preparing for professional certifications

---

# Repository Architecture

```text
Enterprise-IT-AI-Knowledge-Platform

├── .claude/
│   └── skills/
│       ├── enterprise-it-consultant/
│       ├── linux-enterprise/
│       ├── microsoft-enterprise/
│       ├── enterprise-networking/
│       ├── virtualization-platforms/
│       ├── git-platforms/
│       ├── container-platforms/
│       ├── kubernetes-platforms/
│       ├── devops-cicd/
│       ├── platform-engineering-gitops/
│       ├── infrastructure-as-code/
│       ├── azure-cloud/
│       ├── aws-cloud/
│       ├── gcp-cloud/
│       ├── cloud-architecture-finops/
│       ├── cyber-security/
│       ├── observability-sre/
│       └── ai-for-it/

├── reasoning/
├── knowledge/
├── quality/
├── scripts/
├── tests/
├── docs/
└── .github/
````

---

# Project Components

## 1. Claude Skills

Each technology has its own dedicated Skill.

Examples:

* Linux
* Microsoft
* Kubernetes
* Docker
* Azure
* AWS
* GCP
* DevOps
* GitHub
* GitLab
* Networking
* Cyber Security
* Platform Engineering
* Infrastructure as Code

Each Skill contains:

* Identity
* Thinking Model
* Architecture Guidance
* Troubleshooting
* Best Practices
* Learning Framework
* Playbooks
* Labs
* Official Sources
* Roadmap

---

## 2. Reasoning Engine

The Reasoning Engine is the decision-making layer of the platform.

It contains reusable frameworks for:

* Root Cause Analysis
* Problem Decomposition
* Architecture Review
* Technology Selection
* Migration Planning
* Trade-off Analysis
* Security Review
* Cost Optimization
* Teaching Framework
* Validation

Instead of generating answers directly, Claude first reasons about the problem using these frameworks.

---

## 3. Knowledge Platform

Reusable enterprise knowledge.

Includes:

* Architecture Patterns
* Decision Frameworks
* Migration Guides
* Enterprise Playbooks
* Troubleshooting Trees
* Certification Notes
* Interview Questions
* Enterprise Labs

---

## 4. Production Knowledge Base

Contains generalized production incident patterns.

Examples:

* Linux OOM
* DNS Failure
* Exchange Online Mail Flow
* Kubernetes Pod Pending
* Container CrashLoopBackOff
* IAM AccessDenied
* Cloud Cost Spike
* Compromised Account
* CI/CD Runner Incident

Each incident follows a standard structure:

* Symptoms
* Impact
* Risk
* Root Cause Candidates
* Investigation
* Containment
* Resolution
* Validation
* Rollback
* Prevention

---

# Installation

## Prerequisites

Before installation, ensure you have:

* Git installed
* Claude Code installed
* Access to a Claude-compatible environment
* Python 3.10+ (for validation tools)

---

## Option 1 – Project Installation

Clone the repository:

```bash
git clone https://github.com/<your-account>/Enterprise-IT-AI-Knowledge-Platform.git
```

Navigate into the project:

```bash
cd Enterprise-IT-AI-Knowledge-Platform
```

Copy the required Skill folders into your Claude Code project:

```text
your-project/

└── .claude/
    └── skills/
```

Example:

```bash
cp -r .claude/skills/* ~/your-project/.claude/skills/
```

---

## Option 2 – Global Installation

Install Skills globally:

```text
~/.claude/skills/
```

Example:

```text
~/.claude/

└── skills/
    ├── linux-enterprise/
    ├── kubernetes-platforms/
    ├── azure-cloud/
    └── ...
```

Claude Code will automatically detect installed Skills.

---

# How To Use

After installation, start Claude Code inside your project.

Example:

```bash
claude
```

Claude will automatically identify available Skills and use the appropriate knowledge modules.

---

# How Claude Uses This Repository

```text
User Question

↓

Intent Detection

↓

Skill Selection

↓

Reasoning Engine

↓

Knowledge Platform

↓

Production Knowledge

↓

Validation

↓

Professional Answer
```

Claude only loads the Skills and knowledge required for the current task, keeping responses focused and reducing unnecessary context.

---

# Example Usage Scenarios

## Kubernetes Troubleshooting

Prompt:

```text
Diagnose why my Kubernetes Pods remain in Pending state.
```

Expected output:

* Possible causes
* Investigation steps
* kubectl commands
* Risk analysis
* Permanent remediation
* Validation steps

---

## Linux Incident Analysis

Prompt:

```text
Perform a complete root cause analysis for this Linux service failure.
```

Expected output:

* Service analysis
* Log investigation
* Dependency checks
* Root cause candidates
* Recovery plan

---

## Cloud Architecture

Prompt:

```text
Design an enterprise Azure Landing Zone for a multinational company.
```

Expected output:

* Architecture design
* Security model
* Network topology
* Governance
* Cost considerations

---

## DevOps Review

Prompt:

```text
Review my CI/CD pipeline and identify security, reliability and performance improvements.
```

Expected output:

* Pipeline analysis
* Security findings
* Optimization recommendations
* Best practices

---

## Security Assessment

Prompt:

```text
Perform a Zero Trust architecture review of my environment.
```

Expected output:

* Identity review
* Network security analysis
* Access control recommendations
* Improvement roadmap

---

## Education Mode

Prompt:

```text
Explain Kubernetes networking from first principles as if teaching a university class.
```

Expected output:

* Concept explanation
* Architecture diagrams
* Examples
* Practical exercises

---

# Validation

The repository includes automated validation tools.

Validate repository structure:

```bash
python scripts/validate_repository.py
```

Generate repository inventory:

```bash
python scripts/build_inventory.py
```

Check knowledge freshness:

```bash
python scripts/check_freshness.py
```

Run automated tests:

```bash
pytest
```

---

# Contributing

Contributions are welcome.

Before opening a Pull Request:

1. Follow the repository structure.
2. Use the knowledge asset template.
3. Reference official documentation when appropriate.
4. Include validation and rollback steps.
5. Run the validation script.
6. Ensure new content integrates with existing Skills.

Please read:

* CONTRIBUTING.md
* SECURITY.md
* CODE_OF_CONDUCT.md

---

# Roadmap

Future development includes:

* Thousands of production incident patterns
* Enterprise architecture catalog
* Interactive lab generator
* Certification learning paths
* Automated benchmark suite
* AI-assisted documentation updates
* MCP integration
* Knowledge graph
* Enterprise search engine
* Multi-model support

---

# License

Released under the MIT License.

---

# Disclaimer

This repository is designed to improve AI-assisted technical consulting and education.

Always validate recommendations in a non-production environment before applying them to critical systems.

Production changes should follow your organization's change management, security, and operational procedures.

```
```
