# Failed Change and Rollback Playbook

1. Stop further rollout.
2. Determine blast radius and data compatibility.
3. Preserve logs and deployment evidence.
4. Compare current state to the approved change record.
5. Invoke documented rollback when its preconditions remain valid.
6. If rollback is unsafe, execute forward-fix under incident command.
7. Validate application, dependencies, data, security, and user transaction.
8. Reconcile configuration and source of truth.
9. Document why pre-change testing did not detect the failure.
