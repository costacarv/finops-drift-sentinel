# FinOps & Drift Sentinel

A **zero-cost** portfolio project (no paid AWS resources provisioned) that combines:
- **Terraform** as a logical simulation manifest generator (`data/simulated_network_manifest.json`).
- **Python API (`sentinel-api`)** built with FastAPI and Pydantic to audit *tags*, IaC *drift*, and *cost spikes*.
- **Automated tests (`pytest`)** covering business rules and HTTP contracts.
- **Multi-stage Docker container (`Dockerfile`)** running as a non-root user.
- **CI/CD with GitHub Actions**, featuring a blocking *gate* for `HIGH` findings, automatic Pull Request comment updates (*upsert*), and code quality analysis via SonarQube Cloud.

## Architecture & Project Structure

```text
finops-drift-sentinel/
├── .github/workflows/
│   └── ci-sentinel.yml          # HCL validation, pytest, HIGH gate, PR upsert & Docker build
├── apps/sentinel-api/
│   ├── Dockerfile               # Multi-stage build (builder + non-root runtime)
│   ├── .dockerignore
│   ├── pyproject.toml
│   ├── src/sentinel_api/        # FastAPI app, Pydantic models & analyzer.py
│   └── tests/                   # test_analyzer.py and test_api.py
├── data/
│   ├── mock_billing.json
│   └── simulated_network_manifest.json
└── infra/terraform/             # Zero-cost configuration and simulated manifests