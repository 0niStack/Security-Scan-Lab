REPO  ?= $(abspath ../00-vulnerable-app)
IMAGE ?= zricethezav/gitleaks:latest
GL     = docker run --rm \
	    -v $(REPO):/repo:ro -v $(CURDIR)/reports:/out \
	    -v $(CURDIR)/.gitleaks.toml:/config.toml:ro \
	    -e GIT_CONFIG_COUNT=1 -e GIT_CONFIG_KEY_0=safe.directory -e GIT_CONFIG_VALUE_0='*' \
	    $(IMAGE)

.PHONY: help git dir reveal json ci clean
help: ## Show targets
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}{printf "  %-8s %s\n",$$1,$$2}'

git: ## Scan full git history (finds the deleted token)
	-$(GL) git /repo -c /config.toml --redact -v

dir: ## Scan current files only (misses the deleted token)
	-$(GL) dir /repo -c /config.toml --redact -v

reveal: ## Same as git, but print secrets unredacted (lab only)
	-$(GL) git /repo -c /config.toml -v

json: ## Write reports/gitleaks.json
	-$(GL) git /repo -c /config.toml --redact -r /out/gitleaks.json -f json
	@echo "report: reports/gitleaks.json"

ci: ## Like git, but exit 1 if anything is found (use in pipelines)
	$(GL) git /repo -c /config.toml --redact --exit-code 1

clean: ## Delete reports
	rm -f reports/*
