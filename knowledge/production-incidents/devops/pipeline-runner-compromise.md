# CI/CD runner suspected compromised

## Metadata

- Asset ID: INC-DEVO-PIPELINE_RUNNER_COMPROMISE
- Domain: Devops
- Asset type: Production incident pattern
- Status: Reviewed
- Version scope: Product-agnostic unless stated
- Last reviewed: 2026-07-10
- Evidence type: Generalized operational pattern
- Related skills: devops-cicd, git-platforms, cyber-security

> This is a generalized, synthetic incident pattern. It does not claim to
> reproduce a confidential customer incident.

## Symptoms

Unexpected commands, artifact changes, outbound traffic, credential use, or modified pipeline behavior.

## Impact and risk

Software supply-chain compromise and secret exposure.

## Likely fault domains

Persistent self-hosted runner, untrusted pull request, vulnerable action/plugin, leaked token, malicious dependency.

## Triage

Stop affected pipeline, identify runner, repositories, credentials, artifacts, and time window; preserve disk/log evidence.

## Diagnostic path

Review workflow history, runner logs, process/network activity, token usage, artifact hashes, dependency changes, and provenance.

## Immediate containment

Quarantine runner, revoke credentials, block artifact promotion, freeze affected releases, and notify owners.

## Permanent remediation

Rebuild runner from trusted image, rotate secrets, patch workflow, validate source and dependencies, regenerate signed artifacts.

## Validation

Clean runner executes known test; new artifacts have expected provenance; affected credentials show no unauthorized use.

## Rollback or recovery

Restore pipeline from reviewed commit and trusted runner pool.

## Prevention

Ephemeral runners, least privilege, untrusted-code isolation, pinned actions, provenance, signing, and egress controls.

## Escalation triggers

Production artifact compromise, signing-key exposure, widespread runner pool impact, or confirmed malicious release.
