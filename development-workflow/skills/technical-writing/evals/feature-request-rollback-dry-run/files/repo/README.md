# deployctl

Internal CLI for deploying and rolling back services.

- `deployctl deploy <service> <tag>` — deploy a tagged release (supports
  `--dry-run`)
- `deployctl rollback <service>` — roll back to the previous release
