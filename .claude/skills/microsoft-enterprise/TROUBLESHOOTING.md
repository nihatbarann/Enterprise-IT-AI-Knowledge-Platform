# Microsoft Troubleshooting Framework

## Identity and sign-in

Check:

1. User source and synchronization state
2. Password or authentication method
3. License and account state
4. Conditional Access result
5. MFA and authentication strength
6. Device state and compliance
7. Token claims and cached credentials
8. Federation, certificate, and time
9. Sign-in logs and correlation IDs

## Exchange Online mail flow

Classify:

- internal or external,
- inbound or outbound,
- single recipient or broad scope,
- accepted or rejected,
- transport, spam, quarantine, connector, or client issue.

Use message trace, NDR details, headers, connectors, transport rules, accepted
domains, remote domains, Defender policies, DNS, SPF, DKIM, DMARC, and TLS.

## Active Directory

Check replication, DNS, time, site topology, secure channel, SYSVOL, GPO
processing, permissions, and event logs. Never treat DNS as a secondary detail
in AD incidents.
