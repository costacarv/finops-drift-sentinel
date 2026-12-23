from .models import AuditReport, BillingCatalog, Finding

REQUIRED_TAGS = {"Project", "Environment", "OwnerSquad", "CostCenter"}


def run_audit(manifest: dict, billing: BillingCatalog) -> AuditReport:
    findings: list[Finding] = []
    manifest_tags = manifest.get("tags", {})

    # 1. Valida consistência de tags no manifesto gerado pelo Terraform
    missing_manifest_tags = sorted(REQUIRED_TAGS - set(manifest_tags.keys()))
    if missing_manifest_tags:
        findings.append(
            Finding(
                resource_id="network_manifest",
                severity="MEDIUM",
                category="MISSING_TAGS",
                message=f"Manifesto sem tags obrigatórias: {', '.join(missing_manifest_tags)}",
            )
        )

    total_cost = 0.0

    # 2. Cruza cada item de custo fictício com as regras de governança
    for item in billing.items:
        total_cost += item.monthly_cost

        missing_tags = sorted(REQUIRED_TAGS - set(item.tags.keys()))
        if missing_tags:
            findings.append(
                Finding(
                    resource_id=item.resource_id,
                    severity="HIGH" if item.monthly_cost >= 50 else "MEDIUM",
                    category="MISSING_TAGS",
                    message=f"Sem tags FinOps: {', '.join(missing_tags)}",
                )
            )

        managed_by = item.tags.get("ManagedBy", "unknown")
        if "terraform" not in managed_by:
            findings.append(
                Finding(
                    resource_id=item.resource_id,
                    severity="HIGH",
                    category="DRIFT",
                    message=f"Recurso fora do controle IaC (ManagedBy={managed_by})",
                )
            )

        if item.previous_month_cost > 0:
            growth = (item.monthly_cost - item.previous_month_cost) / item.previous_month_cost
            if growth >= 0.30:
                findings.append(
                    Finding(
                        resource_id=item.resource_id,
                        severity="MEDIUM",
                        category="COST_SPIKE",
                        message=f"Aumento de {growth:.0%} frente ao mês anterior",
                    )
                )

    return AuditReport(
        project=manifest.get("project", "sentinel"),
        environment=manifest.get("environment", "dev"),
        total_monthly_cost=round(total_cost, 2),
        currency=billing.currency,
        findings=findings,
    )