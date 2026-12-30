# Installation and runtime prerequisites

## Offline pattern

The bundled IntelOwl job-result fixture is summarized with Python's standard library. It does not require Docker, an IntelOwl service, analyzer API keys, observables, or network access:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional IntelOwl deployment

The README lists IntelOwl via Docker but provides no pinned deployment manifest or validated local startup procedure. Use the official [IntelOwl project documentation](https://intelowl.readthedocs.io/) and the deployment files for one exact release. Record image digests, Docker/Compose versions, backing services, required secrets, analyzer integrations, ports, volumes, and resource requirements before claiming reproducibility.

Analyzer/API keys must be injected using a secret manager or untracked local configuration. Use synthetic observables and disposable service state. Keep the UI/API private and do not run enrichment jobs against third-party observables without authorization.

**Status: offline fixture runnable; live IntelOwl service, analyzer integrations, and API behavior remain unverified.**
