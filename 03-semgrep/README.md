# 03 - Semgrep

Static analysis (SAST). Reads **code patterns** instead of secrets, so it finds
the bugs that 01 and 02 cannot.

## Run

```bash
make scan      # p/default
make python    # p/python
make owasp     # p/owasp-top-ten
make secrets   # p/secrets
make custom    # our rules, works offline
make json      # or: make sarif
make ci        # exit 1 on findings
```

Registry rules (`p/...`) are downloaded, so those targets need internet.

## What you should see (against `00-vulnerable-app`)

| Finding | Line in `app.py` |
|---|---|
| SQL injection (f-string in `execute`) | `/user` |
| Command injection (`subprocess` + `shell=True`) | `/ping` |
| `eval` on user input | `/calc` |
| MD5 weak hash | `/hash` |
| `pickle.loads` deserialization | `/load` |
| `debug=True` | `app.run` |
| hardcoded secrets (`p/secrets`) | top of file |

Each result shows rule id, severity, file:line and a fix hint.

## Custom rules

`rules/custom.yml` has two small rules (`lab-sqli-fstring`, `lab-debug-true`).
A rule is just a code pattern: `$DB.execute(f"...")` matches any f-string query.
Add your own and run `make custom`.

## Tips

- Silence a false positive on one line with `# nosemgrep: <rule-id>`.
- Use `--severity ERROR` to fail CI only on the serious ones.
- Good fit for AI-generated code: it flags the classic insecure patterns models repeat.
