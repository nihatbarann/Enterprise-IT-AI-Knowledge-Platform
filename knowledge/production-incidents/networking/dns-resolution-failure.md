# Enterprise DNS resolution failure

## Metadata

- Asset ID: INC-NETW-DNS_RESOLUTION_FAILURE
- Domain: Networking
- Asset type: Production incident pattern
- Status: Reviewed
- Version scope: Product-agnostic unless stated
- Last reviewed: 2026-07-10
- Evidence type: Generalized operational pattern
- Related skills: enterprise-networking, observability-sre

> This is a generalized, synthetic incident pattern. It does not claim to
> reproduce a confidential customer incident.

## Symptoms

Names fail to resolve, resolve slowly, or return inconsistent answers; IP connectivity may still work.

## Impact and risk

Application outage, authentication failure, and cascading service discovery problems.

## Likely fault domains

Client resolver, DHCP options, cache, recursive resolver, forwarding, authoritative zone, delegation, DNSSEC, firewall, MTU.

## Triage

Determine affected names, clients, sites, record types, response codes, and last known-good state.

## Diagnostic path

Compare `dig`/`nslookup` against client and authoritative servers; inspect recursion, delegation, TTL, cache, packet flow, and server logs.

## Immediate containment

Use a validated alternate resolver only as temporary mitigation; preserve query evidence.

## Permanent remediation

Correct record, zone, delegation, forwarding, access, capacity, or network cause; flush caches only when justified.

## Validation

Authoritative and recursive queries return expected records and applications recover from multiple sites.

## Rollback or recovery

Restore prior zone/version or forwarding configuration; remove temporary resolver override.

## Prevention

Synthetic DNS checks, zone version control, redundancy, capacity monitoring, and change validation.

## Escalation triggers

AD-integrated DNS broad failure, DNSSEC validation failure, suspected poisoning, or control-plane loss.
