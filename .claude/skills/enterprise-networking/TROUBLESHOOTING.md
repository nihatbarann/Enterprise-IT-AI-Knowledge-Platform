# Network Troubleshooting Framework

## "Internet is down"

Do not assume a single cause. Determine:

1. Link and interface state
2. IP address, mask, gateway, and DHCP lease
3. Local ARP/ND and VLAN
4. Default route and routing table
5. DNS resolution
6. Firewall, ACL, proxy, and NAT
7. Upstream routing or ISP
8. TLS or application-layer failure

## Application connectivity

Test progressively:

- local socket and service,
- same-subnet path,
- routed path,
- DNS result,
- TCP/UDP handshake,
- TLS handshake,
- HTTP/application response.

## Packet capture

Capture as close as possible to both ends. Use timestamps and filters. Compare
SYN, SYN-ACK, ACK, retransmissions, resets, ICMP, DNS, TLS, and application
behavior. A capture without a path hypothesis is noise, not analysis.
