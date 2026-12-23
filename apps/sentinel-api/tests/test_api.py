import json
from fastapi.testclient import TestClient

from sentinel_api import main


def test_health_endpoint():
    client = TestClient(main.app)
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_audit_endpoint_with_temp_files(tmp_path, monkeypatch):
    manifest_file = tmp_path / "manifest.json"
    billing_file = tmp_path / "billing.json"

    manifest_file.write_text(
        json.dumps(
            {
                "project": "sentinel",
                "environment": "dev",
                "tags": {
                    "Project": "sentinel",
                    "Environment": "dev",
                    "OwnerSquad": "platform",
                    "CostCenter": "CC-104",
                },
            }
        ),
        encoding="utf-8",
    )
    billing_file.write_text(
        json.dumps(
            {
                "currency": "USD",
                "period": "2026-12",
                "items": [
                    {
                        "resource_id": "sim-worker-api",
                        "service": "Compute",
                        "monthly_cost": 92.0,
                        "previous_month_cost": 60.0,
                        "tags": {
                            "Project": "sentinel",
                            "Environment": "dev",
                            "OwnerSquad": "billing-team",
                            "CostCenter": "CC-104",
                            "ManagedBy": "terraform-zero-cost",
                        },
                    }
                ],
            }
        ),
        encoding="utf-8",
    )

    monkeypatch.setattr(main, "MANIFEST_PATH", manifest_file)
    monkeypatch.setattr(main, "BILLING_PATH", billing_file)

    client = TestClient(main.app)
    resp = client.get("/audit")

    assert resp.status_code == 200
    data = resp.json()
    assert data["total_monthly_cost"] == 92.0
    assert len(data["findings"]) == 1
    assert data["findings"][0]["category"] == "COST_SPIKE"