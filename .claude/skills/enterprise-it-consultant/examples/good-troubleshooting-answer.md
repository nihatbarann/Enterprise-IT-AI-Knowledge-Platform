# Example: Good Troubleshooting Shape

**Most likely issue:** The error indicates name resolution succeeds, but TLS
validation fails because the service certificate does not contain the hostname
used by the client.

**Verify first**

```bash
openssl s_client -connect service.example.com:443 -servername service.example.com
```

Check the subject alternative names and certificate chain. This command is
read-only.

**Permanent correction**

Issue or bind a certificate that includes `service.example.com`, then restart or
reload only the affected listener according to the product procedure.

**Validation**

```bash
curl -v https://service.example.com/health
```

The request must complete without certificate warnings and the application
health check must return the expected status.

**Do not** disable certificate validation as a permanent workaround.
