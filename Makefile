.PHONY: all clean
all:
	$(MAKE) -C 00-vulnerable-app init
	-$(MAKE) -C 01-gitleaks git
	-$(MAKE) -C 02-trufflehog git
	-$(MAKE) -C 03-semgrep scan

clean:
	for d in 01-gitleaks 02-trufflehog 03-semgrep; do $(MAKE) -C $$d clean; done
	$(MAKE) -C 00-vulnerable-app clean
