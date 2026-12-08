# secure-cicd-pipelines

A reference GitHub Actions pipeline that puts four security checks in front of every merge, and a release gate that fails the build on serious findings.

| Stage | Tool | What it catches | Runs on |
|---|---|---|---|
| Secrets | Gitleaks | Keys, tokens and passwords committed to git | every PR and push |
| SAST | Semgrep | Insecure code patterns | every PR and push |
| SCA | Trivy | Vulnerable dependencies | every PR and push |
| Gate | `scripts/gate.py` | Fails if criticals > 0 or highs > 5 (configurable) | after SCA |
| DAST | OWASP ZAP baseline | Runtime web issues | manual run, with a test URL |

## Why it is built this way

- **Fail early, fail loudly.** Checks run on pull requests, so problems are fixed before merge, when it is cheapest.
- **A gate you can tune.** `scripts/gate.py` reads Trivy's JSON report and applies thresholds you set per repo. Start strict on criticals and loosen the rest while you clear the backlog.
- **Least privilege.** The workflow requests read-only repository permissions.
- **DAST only against test environments.** The ZAP job runs only when you supply a target URL by hand. Never point it at a system you are not authorized to test.

## Use it

1. Copy `.github/workflows/secure-pipeline.yml` and `scripts/gate.py` into your repository.
2. Open a pull request and look at the checks.
3. To run DAST: Actions -> secure-pipeline -> Run workflow, and enter a test site URL.

The `app/` folder is a tiny Flask service so the pipeline has something to scan.

## Hardening checklist for production use

- Pin every action to a full commit SHA instead of a version tag
- Make these checks required in branch protection rules
- Add container image scanning (`trivy image`) and an SBOM step
- Send findings to your ticketing system (see `ai-vuln-triage-agent`)

MIT licensed.
