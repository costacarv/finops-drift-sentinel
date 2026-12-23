locals {
  azs = ["simulated-az-1a", "simulated-az-1b"]

  public_subnets  = [for idx, _ in local.azs : cidrsubnet(var.vpc_cidr, 8, idx)]
  private_subnets = [for idx, _ in local.azs : cidrsubnet(var.vpc_cidr, 8, idx + 10)]

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    OwnerSquad  = var.owner_squad
    CostCenter  = var.cost_center
    ManagedBy   = "terraform-zero-cost"
  }
}