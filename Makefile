.PHONY: validate status log spk001-static spk001-test

validate:
	python tooling/validate_phase0.py

status:
	python tooling/phase0_status.py

log:
	git log --oneline --decorate --reverse

spk001-static:
	$(MAKE) -C spikes/001-tenant-rls static

spk001-test:
	$(MAKE) -C spikes/001-tenant-rls test
