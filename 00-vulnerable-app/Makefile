.PHONY: help init run clean
help: ## Show targets
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}{printf "  %-8s %s\n",$$1,$$2}'

init: ## Create git history containing a deleted (leaked) secret
	./scripts/init-history.sh

run: ## Run the vulnerable app on :5000 (needs: pip install -r requirements.txt)
	python3 app.py

clean: ## Remove the git history
	rm -rf .git legacy_settings.py
