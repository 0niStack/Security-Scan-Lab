# 02 - TruffleHog

Secret scanner with **verification**: for many detectors (AWS, GitHub, Stripe...)
it calls the provider API to check if the credential still works.

## Run

```bash
make git        # history, all results
make fs         # working tree only
make verified   # only LIVE secrets
make json       # reports/trufflehog.json
make ci         # fails the job on any result
```

## What you should see

- Detectors such as `AWS`, `Github`, `Stripe` on `app.py`, `.env` and the deleted token in history
- `Verified: false`, because the lab keys are fake. `make verified` prints **nothing**.
  With a real leaked key it would show `Verified: true`, which means: rotate now.

## Gitleaks vs TruffleHog

| | Gitleaks | TruffleHog |
|---|---|---|
| Speed | very fast | slower (800+ detectors, network checks) |
| Strength | custom regex rules, pre-commit | verification of live secrets |
| Use for | every commit / PR | triage, audits, full-history sweeps |

Run both: Gitleaks as the fast gate, TruffleHog to decide what is urgent.

## Notes

- Needs internet for verification. Add `--no-verification` to stay offline.
- Other sources: `github --repo=<url>`, `s3`, `docker --image=<img>`.
