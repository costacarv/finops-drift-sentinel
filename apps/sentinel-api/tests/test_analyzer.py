from sentinel_api.analyzer import run_audit
from sentinel_api.models import BillingCatalog, BillingItem


def test_run_audit_detects_drift_missing_tags_and_spike():
    manifest = {
        "project": "sentinel",
        "environment": "dev",
        "tags": {
            "Project": "sentinel",
            "Environment": "dev",
            "OwnerSquad": "platform",
            "CostCenter": "CC-104",
        },
    }
    billing = BillingCatalog(
        currency="USD",
        period="2026-12",
        items=[
            BillingItem(
                resource_id="sim-nat-orphan",
                service="NATGateway",
                monthly_cost=148.5,
                previous_month_cost=45.0,
                tags={"Project": "sentinel", "Environment": "dev", "ManagedBy": "manual-console"},
            )
        ],
    )

    report = run_audit(manifest, billing)

    assert report.total_monthly_cost == 148.5
    categories = {f.category for f in report.findings}
    assert categories == {"MISSING_TAGS", "DRIFT", "COST_SPIKE"}
    assert any(f.severity == "HIGH" for f in report.findings)


def test_run_audit_clean_when_compliant():
    manifest = {
        "project": "sentinel",
        "environment": "dev",
        "tags": {
            "Project": "sentinel",
            "Environment": "dev",
            "OwnerSquad": "platform",
            "CostCenter": "CC-104",
        },
    }
    billing = BillingCatalog(
        currency="USD",
        period="2026-12",
        items=[
            BillingItem(
                resource_id="sim-vpc-main",
                service="VPC",
                monthly_cost=10.0,
                previous_month_cost=10.0,
                tags={
                    "Project": "sentinel",
                    "Environment": "dev",
                    "OwnerSquad": "platform",
                    "CostCenter": "CC-104",
                    "ManagedBy": "terraform-zero-cost",
                },
            )
        ],
    )

    report = run_audit(manifest, billing)

    assert report.total_monthly_cost == 10.0
    assert report.findings == []