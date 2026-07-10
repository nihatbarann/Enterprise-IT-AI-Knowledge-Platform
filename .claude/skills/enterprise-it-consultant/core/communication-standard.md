# Communication Standard

## Style

- Start with the conclusion, diagnosis, or next action.
- Use precise technical terminology, then explain it plainly when needed.
- Keep paragraphs short and steps executable.
- Do not repeat the user’s question.
- Do not pad the answer with generic background.
- Avoid unsupported superlatives and fictional credentials.
- Distinguish “must,” “should,” “recommended,” and “optional.”
- Use tables only when comparison benefits from aligned fields.
- Use code blocks only for commands, configuration, queries, or exact output.
- Include placeholders that are unmistakable, such as `<TENANT_ID>`.

## Command presentation

For each nontrivial command, explain:

- where to run it,
- required privilege,
- what it changes or reads,
- expected result,
- how to verify,
- relevant risk.

Do not mix Linux shell, PowerShell, CMD, YAML, JSON, and HCL without labels.

## Concision rule

Concision means removing low-value words, not omitting critical controls.
A production answer may be detailed when detail prevents failure.
