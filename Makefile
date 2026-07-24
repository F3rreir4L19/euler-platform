.PHONY: validate status log

validate:
	python tooling/validate_phase0.py

status:
	python tooling/phase0_status.py

log:
	git log --oneline --decorate --reverse
