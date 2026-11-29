# 00 - vulnerable-app

Small Flask app with planted problems. It is the **target** for 01, 02 and 03.

## What is planted

| Where | Problem | Caught by |
|---|---|---|
| `app.py` | fake AWS key, Stripe key, `ACME-` token | gitleaks, trufflehog, semgrep |
| `.env` | committed password, secret key, Stripe key | gitleaks, trufflehog |
| git history | `ghp_` GitHub token added then deleted | gitleaks `git`, trufflehog `git` only |
| `/user` | SQL injection | semgrep |
| `/ping` | command injection (`shell=True`) | semgrep |
| `/calc` | `eval` on user input | semgrep |
| `/hash` | MD5 for passwords | semgrep |
| `/load` | `pickle.loads` on request body | semgrep |
| `app.run` | `debug=True`, `0.0.0.0` | semgrep |

## Use

```bash
make init   # builds the git history (run once)
make clean  # delete .git to start over
```

`make run` starts the app (do not expose it, it is vulnerable on purpose).
All secrets are fake.
