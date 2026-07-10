# MTU black-hole across VPN or cloud path

## Metadata

- Asset ID: INC-NETW-MTU_BLACK_HOLE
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

Small packets succeed while large TLS, file transfer, or application requests hang or reset.

## Impact and risk

Intermittent application failure difficult to diagnose; performance degradation.

## Likely fault domains

Tunnel overhead, path MTU discovery blocked, ICMP filtering, inconsistent interface MTU, encapsulation.

## Triage

Identify source/destination, tunnel path, failing payload size, and whether only specific protocols fail.

## Diagnostic path

Use controlled ping/trace with DF where supported, packet capture, interface/tunnel MTU review, MSS behavior, and ICMP analysis.

## Immediate containment

Temporarily clamp MSS or reduce endpoint MTU only after confirming path behavior.

## Permanent remediation

Correct tunnel/interface MTU and allow required ICMP; standardize path design.

## Validation

Large transfers, TLS handshakes, and application transactions succeed without fragmentation anomalies.

## Rollback or recovery

Remove temporary MSS/MTU override and restore prior tunnel configuration.

## Prevention

Path MTU tests, tunnel standards, ICMP policy review, and pre-production validation.

## Escalation triggers

Multiple encrypted links affected, provider path change, or inability to capture both sides.
