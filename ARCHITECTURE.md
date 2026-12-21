# Architecture

The public vault is edited in Obsidian on any device and pushed with the Enveloppe plugin directly into this repository's `content/` tree. `content/` is the single source of truth for published articles; Quartz and GitHub Actions consume it as-is.

```text
Obsidian (Enveloppe) --GitHub API--> content --Quartz--> public --Pages--> Web
```

There is no local `PublicVault` mirror, no local publish script and no separate publishing manifest. Enveloppe only uploads notes marked with `publish: true`; unpublishing or deleting a note triggers cleanup of the corresponding file in `content/`.

GitHub Actions runs validation, unit tests and secret/symlink scans against `content/` before building with Quartz. It scans the generated `public/` tree again before deploying. The build job has read-only repository permission; only the deploy job receives Pages and OIDC write permissions. The workflow is triggered by pushes to `main` (or manually) and uses Node.js 24.

`scripts/validate_config.py` checks the base URL and repository invariants, including symlink-free content and expected official Pages actions. `scripts/security_scan.py` provides fail-closed scanning for common secrets (including classic and fine-grained GitHub tokens), sensitive filenames and symlinks. `scripts/audit_dependencies.py` remains available for periodic dependency review but is not a required per-publish CI step.
