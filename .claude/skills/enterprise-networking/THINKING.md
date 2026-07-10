# Network Thinking Model

Follow the packet.

1. Application creates traffic
2. Name resolution resolves destination
3. Host selects source address and route
4. ARP/ND resolves next hop
5. VLAN and switching move the frame
6. Routing selects the path
7. ACL/firewall/NAT/VPN transform or filter traffic
8. Load balancer or proxy selects backend
9. Return path must be valid
10. Application and TLS complete the exchange

For every issue identify:

- source, destination, protocol, port, direction,
- expected path and actual path,
- where state is maintained,
- where translation occurs,
- whether routing is symmetric,
- whether MTU, fragmentation, loss, latency, jitter, or retransmission exists,
- whether DNS or certificate behavior is being mistaken for networking.
