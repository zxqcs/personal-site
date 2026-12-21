# Agent operating rules

## Immutable boundaries

- Never search for, enumerate, open, index, or modify any Private Vault.
- `content/` in this repository is the single source of truth for published articles. It is maintained through Obsidian and the Enveloppe plugin; do not reproduce the old local `PublicVault` publishing pipeline.
- Never create a symlink inside `content/`.
- Never weaken a failed security check to make a publication succeed.
- Never add credentials, Enveloppe plugin configuration containing tokens, `.obsidian/`, `.env`, absolute user paths, or Private Vault data to Git.
- Never force-push or rewrite public history without explicit user approval and a security review.

## Agent allocation

- Use `gpt-5.6-luna` at low effort for bounded mechanical work: inventory, formatting, routine tests, file-list comparisons, and log summaries.
- Use `gpt-5.6-terra` or `gpt-5.6-sol` for ordinary implementation and Quartz compatibility fixes.
- Reserve `gpt-6-astra` with high effort for architecture, privacy/security decisions, suspected credential exposure, destructive recovery, and ambiguous failures.
- Low-cost agents may report a failed gate but may not waive it or decide that suspicious material is safe to publish.

## Required workflow

1. Write prose in the publishing vault and mark publishable notes with `publish: true`.
2. Review the note for private or sensitive material; automated scans are only a backstop.
3. Let Enveloppe upload the note to `content/` on `main`.
4. Confirm GitHub Actions validation, tests, security scans and Quartz build pass.
5. Verify the deployed page; do not bypass or weaken checks when they fail.
