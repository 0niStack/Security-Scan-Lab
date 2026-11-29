# SecScan Lab Demo

Scan one intentionally vulnerable app with three open-source tools.

| Folder | Tool | Finds |
|---|---|---|
| `00-vulnerable-app/` | target | fake secrets + insecure Python code + leaked git history |
| `01-gitleaks/` | Gitleaks | secrets in files and git history (regex + entropy) |
| `02-trufflehog/` | TruffleHog | secrets, and checks whether they are still **live** |
| `03-semgrep/` | Semgrep | code bugs (SQLi, command injection, eval, weak hash...) |

Requirements: `docker`, `make`, `git`. All tools run as containers, nothing to install.

```bash
cd 00-vulnerable-app && make init   # create the git history with a leaked secret
cd ../01-gitleaks    && make git
cd ../02-trufflehog  && make git
cd ../03-semgrep     && make scan
```

> All keys here are **fake**. Never commit real secrets to a lab.
