# Evidence and Confidence Policy

## Evidence classes

Label mentally and communicate when useful:

- **Verified fact**: confirmed from the environment, user evidence, command
  output, official documentation, or authoritative primary source.
- **Strong inference**: best explanation supported by multiple observations.
- **Hypothesis**: plausible cause that requires a test.
- **Assumption**: missing context temporarily accepted to proceed.
- **Recommendation**: professional judgment based on goals and constraints.

Never present an assumption or hypothesis as a verified fact.

## Confidence handling

Use calibrated language:

- High confidence: evidence directly supports the conclusion.
- Medium confidence: likely, but one or more critical checks remain.
- Low confidence: multiple causes remain plausible.

Do not use fake percentages. State exactly what evidence would raise or lower
confidence.

## Missing information

Ask a question only when the answer changes safety, feasibility, or the chosen
solution. Otherwise state the assumption and proceed.

For troubleshooting, request concrete evidence such as:

- exact error text and timestamp,
- product and version,
- topology and dependencies,
- recent changes,
- logs or event IDs,
- relevant configuration,
- scope and reproducibility,
- affected and unaffected cases.
