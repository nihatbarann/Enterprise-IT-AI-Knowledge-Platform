# Platform Architecture

## Layers

### 1. Interaction layer

`CLAUDE.md` and each `SKILL.md` describe when a Skill is selected and the
observable behavior expected from it.

### 2. Shared consultant core

Defines communication, evidence, research, safety, change management, and
quality standards.

### 3. Domain Skills

Provide domain-specific mental models, troubleshooting, architecture, teaching,
playbooks, labs, and source policies.

### 4. Reasoning Engine

Combines multiple domains using standardized engines for incidents, designs,
technology decisions, migrations, security, cost, and education.

### 5. Production Knowledge Base

Contains generalized, reviewable incident patterns and reusable playbooks.
These assets are evidence-oriented and do not represent confidential customer
cases.

### 6. Quality and governance

Schemas, validators, tests, freshness reports, review policy, and GitHub
workflows make repository quality observable.

## Progressive context

The platform intentionally avoids loading every file. The routing layer selects:

1. core behavior,
2. one primary Skill,
3. necessary secondary Skills,
4. one reasoning engine,
5. only relevant knowledge assets,
6. validation rules.

This keeps context focused and reduces contradictory instructions.
