from pydantic import BaseModel, Field


class BillingItem(BaseModel):
    resource_id: str
    service: str
    monthly_cost: float = Field(ge=0)
    previous_month_cost: float = Field(ge=0)
    tags: dict[str, str] = Field(default_factory=dict)


class BillingCatalog(BaseModel):
    currency: str = "USD"
    period: str
    items: list[BillingItem]


class Finding(BaseModel):
    resource_id: str
    severity: str  # "LOW" | "MEDIUM" | "HIGH"
    category: str  # "DRIFT" | "MISSING_TAGS" | "COST_SPIKE"
    message: str


class AuditReport(BaseModel):
    project: str
    environment: str
    total_monthly_cost: float
    currency: str
    findings: list[Finding]