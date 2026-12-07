<!-- This is a major (breaking change) update-->
<!-- This is a feature update-->
<!-- This is a bug fix-->
# EE 471 – Week 11: CI/CD playground

The Django polls backend from Week 10, with three GitHub Actions pipelines:

| Workflow | File | When | What |
|---|---|---|---|
| CI Semantic Versioning | `.github/workflows/ci_version.yaml` | push to `main` (also PR merges) | computes the next version from the commit messages, updates `VERSION` and `CHANGELOG.md`, tags and releases |
| CI Linting | `.github/workflows/ci_linting.yaml` | pull request to `main` | `ruff check`, `ruff format --check` and `pre-commit run --all-files` |
| CD Localhost | `.github/workflows/cd_localhost.yaml` | after CI Semantic Versioning succeeds | a self-hosted runner deploys the new version to http://127.0.0.1:8000 |

## Commit messages → version

| Commit message | Release |
|---|---|
| `fix: ...` | patch (1.0.0 → 1.0.1) |
| `feat: ...` | minor (1.0.1 → 1.1.0) |
| `BREAKING CHANGE: ...` or `feat!: ...` | major (1.1.0 → 2.0.0) |
| `docs:`, `chore:`, `ci:` ... | no release |

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt pre-commit
pre-commit install          # ruff runs on every commit
python manage.py migrate
python manage.py runserver
```
