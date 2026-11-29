REPO  ?= $(abspath ../00-vulnerable-app)
IMAGE ?= trufflesecurity/trufflehog:latest
TH     = docker run --rm \
	    -v $(REPO):/repo:ro \
	    -e GIT_CONFIG_COUNT=1 -e GIT_CONFIG_KEY_0=safe.directory -e GIT_CONFIG_VALUE_0='*' \
	    $(IMAGE)

.PHONY: help git fs verified json ci clean
help: ## Show targets
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}{printf "  %-8s %s\n",$$1,$$2}'

git: ## Scan full git history (verified + unverified)
	$(TH) git file:///repo --no-update

fs: ## Scan current files only
	$(TH) filesystem /repo --no-update

verified: ## Only secrets confirmed LIVE (expect 0 here: all keys are fake)
	$(TH) git file:///repo --no-update --only-verified

json: ## Write reports/trufflehog.json
	$(TH) git file:///repo --no-update --json > reports/trufflehog.json
	@echo "report: reports/trufflehog.json"

ci: ## Exit non-zero if any result is found (use in pipelines)
	$(TH) git file:///repo --no-update --fail

clean: ## Delete reports
	rm -f reports/*
