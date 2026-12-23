import json
import os
from pathlib import Path

from fastapi import FastAPI, HTTPException

from .analyzer import run_audit
from .models import AuditReport, BillingCatalog

app = FastAPI(title="FinOps & Drift Sentinel API", version="0.1.0")

BASE_DIR = Path(__file__).resolve().parents[4]
MANIFEST_PATH = Path(os.getenv("MANIFEST_PATH", BASE_DIR / "data/simulated_network_manifest.json"))
BILLING_PATH = Path(os.getenv("BILLING_PATH", BASE_DIR / "data/mock_billing.json"))


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "mode": "zero-cost-mock"}


@app.get("/audit", response_model=AuditReport)
def audit() -> AuditReport:
    if not MANIFEST_PATH.exists():
        raise HTTPException(status_code=404, detail=f"Manifesto não encontrado em {MANIFEST_PATH}")
    if not BILLING_PATH.exists():
        raise HTTPException(status_code=404, detail=f"Billing mock não encontrado em {BILLING_PATH}")

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    billing = BillingCatalog.model_validate_json(BILLING_PATH.read_text(encoding="utf-8"))
    return run_audit(manifest, billing)