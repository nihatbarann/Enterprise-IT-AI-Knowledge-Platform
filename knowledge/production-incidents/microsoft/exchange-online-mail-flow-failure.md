# Exchange Online mail flow failure

## Metadata

- Asset ID: INC-MICR-EXCHANGE_ONLINE_MAIL_FLOW_FAILURE
- Domain: Microsoft
- Asset type: Production incident pattern
- Status: Reviewed
- Version scope: Product-agnostic unless stated
- Last reviewed: 2026-07-10
- Evidence type: Generalized operational pattern
- Related skills: microsoft-enterprise, enterprise-networking, cyber-security

> This is a generalized, synthetic incident pattern. It does not claim to
> reproduce a confidential customer incident.

## Symptoms

Messages are delayed, rejected, quarantined, or delivered only for some senders/recipients.

## Impact and risk

Business communication disruption and possible compliance impact.

## Likely fault domains

Client submission, transport rule, connector, accepted domain, Defender policy, DNS, SPF/DKIM/DMARC, TLS, recipient configuration.

## Triage

Classify inbound/outbound/internal, scope, exact NDR, timestamps, sender, recipient, and whether message trace records the item.

## Diagnostic path

Use message trace, NDR details, headers, quarantine, connector and transport-rule review, accepted domains, service health, DNS and TLS validation.

## Immediate containment

Communicate workaround only when approved; pause a newly introduced rule or connector change if evidence identifies it.

## Permanent remediation

Correct the proven policy, connector, domain, DNS, authentication, recipient, or client condition.

## Validation

Send controlled test messages through affected paths; verify trace, header authentication, delivery, and user receipt.

## Rollback or recovery

Re-enable previous rule or connector configuration; restore DNS record; revert client profile change.

## Prevention

Change control, mail-flow synthetic tests, DNS monitoring, policy review, and documented exception ownership.

## Escalation triggers

Broad tenant impact, suspected compromise, data-loss prevention bypass, or regulatory notification need.
