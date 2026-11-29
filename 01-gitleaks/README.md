# 01 - Gitleaks

Fast secret scanner. Matches regex rules (AWS, GitHub, Stripe...) and entropy,
in **files** and in **git history**.

## Run

```bash
make git      # full history (use this by default)
make dir      # working tree only
make json     # reports/gitleaks.json
make ci       # exits 1 on findings, for pipelines
```

## What you should see (against `00-vulnerable-app`)

- `aws-access-token` and `stripe-access-token` in `app.py` and `.env`
- `acme-internal-token` from our custom rule in `.gitleaks.toml`
- `github-pat` in commit "add legacy settings", **only in `make git`**.
  `make dir` misses it because the file was deleted. This is why history scans matter.

Each finding shows `File`, `Line`, `Commit`, `Author`, `RuleID`.
`--redact` hides the secret value in the output.

## Customise

`.gitleaks.toml` extends the default rules and adds one rule. Add an
`[allowlist]` (paths or `regexes`) to silence known false positives.

## If it finds a real secret

1. **Revoke/rotate it first.** Deleting the commit is not enough.
2. Then clean history (`git filter-repo`) if needed.
3. Add a pre-commit hook: `gitleaks git --pre-commit --staged`.
