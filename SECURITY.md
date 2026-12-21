# Security model

## Privacy boundary

Private Vault is out of scope and inaccessible by design: no path is configured, no discovery runs, and no code imports from it. Only material explicitly marked `publish: true` is uploaded by Enveloppe to the repository's `content/`. Moving material into the publishing vault is a conscious manual act. Every visible file in the publishing vault and in `content/` should be treated as potentially public.

## Implemented controls

- Content enters the repository only through explicitly marked notes in the publishing vault.
- Rejection of symbolic links in `content/` by both the configuration validator and the security scanner.
- Value-redacting scans for common private keys, GitHub classic and fine-grained tokens, other credential patterns and sensitive filenames.
- CI scans both source `content/` and the final generated `public/` tree before deployment.
- Workflow keeps read-only repository permission for the build job and limits Pages/OIDC write permission to the deploy job.
- Publishing credentials (for example an Enveloppe GitHub token) stay in local plugin configuration or system credential storage and must never be committed to the public repository.

## Reviewed dependency advisory

The Quartz build uses `globby → fast-glob → micromatch → braces`. The high-severity [GHSA-vfj7-8cjw-p6xm](https://github.com/advisories/GHSA-vfj7-8cjw-p6xm) currently has no patched `braces` release. In this project, glob patterns are fixed by repository code and configuration; the generated GitHub Pages site is static and does not run this dependency for visitors.

`scripts/audit_dependencies.py` permits only this exact advisory, dependency chain and locked versions. Review it periodically or when dependencies change. The routine publishing workflow deliberately does not run it so that multi-device publishing is not blocked; remove the exception when an upstream patched version is available. A patched moderate-severity `brace-expansion` version is already locked.

These controls reduce accidental disclosure; they cannot recognize every private fact, sensitive text inside images/PDFs, or a malicious process that already has local write access. Human review remains mandatory.

## If a secret is published

Stop publishing, revoke or rotate the credential first, and treat the value as compromised. Removing the article or reverting the website does not erase Git history, forks, downloads, logs or caches. Escalate to a high-intelligence security review before any history rewrite or provider-specific purge.
