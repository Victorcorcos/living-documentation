# Living documentation: every command is a fitness function or generates a page.
# Python 3.10+ standard library only; nothing to install.
LIVINGDOC = python3 fitness/livingdoc

.PHONY: help check drift all status review-due weekly adrs-for test hooks

help:           ## list the commands
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | sed 's/:.*## /\t/'

check:          ## the pages and the contract snapshot (offline): run before every PR
	@$(LIVINGDOC) check

drift:          ## the pages and the ADRs against the code repositories
	@$(LIVINGDOC) drift

all:            ## check and drift together
	@$(LIVINGDOC) all

status:         ## regenerate STATUS.md and the generated blocks
	@$(LIVINGDOC) status

review-due:     ## pages past their review date
	@$(LIVINGDOC) review-due

weekly:         ## the weekly report: everything that needs a person
	@$(LIVINGDOC) weekly

adrs-for:       ## the decisions that govern WHERE=<repository:path | path | ClassName>
	@$(LIVINGDOC) adrs-for "$(WHERE)"

test:           ## the fitness functions' and the agent gate's own tests
	@python3 -m unittest discover -s fitness/livingdoc/tests -t fitness/livingdoc
	@python3 -m unittest discover -s .claude/hooks -p 'test_*.py'

hooks:          ## run `make check` before every commit
	@git config core.hooksPath .githooks && echo 'pre-commit hook installed (.githooks/pre-commit)'
