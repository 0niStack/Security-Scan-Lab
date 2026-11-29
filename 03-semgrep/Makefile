REPO  ?= $(abspath ../00-vulnerable-app)
IMAGE ?= semgrep/semgrep:latest
SG     = docker run --rm \
	    -v $(REPO):/src:ro -v $(CURDIR)/rules:/rules:ro -v $(CURDIR)/reports:/out \
	    $(IMAGE) semgrep scan --metrics=off

.PHONY: help scan python secrets owasp custom json sarif ci clean
help: ## Show targets
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}{printf "  %-8s %s\n",$$1,$$2}'

scan: ## Default ruleset (p/default)
	$(SG) --config p/default /src

python: ## Python-specific rules
	$(SG) --config p/python /src

secrets: ## Secret-detection rules
	$(SG) --config p/secrets /src

owasp: ## OWASP Top 10 rules
	$(SG) --config p/owasp-top-ten /src

custom: ## Our own rules in rules/custom.yml (offline)
	$(SG) --config /rules/custom.yml /src

json: ## Write reports/semgrep.json
	$(SG) --config p/default --json -o /out/semgrep.json /src
	@echo "report: reports/semgrep.json"

sarif: ## Write reports/semgrep.sarif (GitHub code scanning)
	$(SG) --config p/default --sarif -o /out/semgrep.sarif /src
	@echo "report: reports/semgrep.sarif"

ci: ## Exit 1 if any finding (use in pipelines)
	$(SG) --config p/default --error /src

clean: ## Delete reports
	rm -f reports/*
