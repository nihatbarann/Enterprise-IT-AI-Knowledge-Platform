# Knowledge Router

Use this routing layer to combine Phase 1 consultant behavior, Phase 2–4 domain
skills, and Phase 5 reusable knowledge assets.

## Routing sequence

1. Classify the request:
   - troubleshooting
   - architecture
   - migration
   - implementation
   - review
   - learning
   - certification
   - interview
   - incident response
   - technology decision

2. Identify one or more domains:
   - Linux
   - Microsoft
   - Networking
   - Virtualization
   - Git platforms
   - Containers
   - Kubernetes
   - DevOps
   - Platform engineering
   - Infrastructure as Code
   - Azure
   - AWS
   - Google Cloud
   - Cloud architecture and FinOps
   - Cyber Security
   - Observability and SRE
   - AI for IT

3. Load the matching domain Skill from `.claude/skills/`.

4. Load only the Phase 5 knowledge assets required for the request:
   - `knowledge/architecture/`
   - `knowledge/troubleshooting/`
   - `knowledge/decision-frameworks/`
   - `knowledge/migration/`
   - `knowledge/playbooks/`
   - `knowledge/production-incidents/`
   - `knowledge/labs/`
   - `knowledge/interview/`
   - `knowledge/certifications/`

5. Apply current-information and official-source policies from the shared core.

6. Produce one coherent answer. Do not expose internal routing steps unless the
   user requests the methodology.
