resource "null_resource" "network_topology" {
  triggers = {
    vpc_cidr        = var.vpc_cidr
    public_subnets  = jsonencode(local.public_subnets)
    private_subnets = jsonencode(local.private_subnets)
    tags            = jsonencode(local.common_tags)
  }
}

resource "local_file" "network_manifest" {
  filename = "${path.module}/../../data/simulated_network_manifest.json"
  content = jsonencode({
    project         = var.project_name
    environment     = var.environment
    vpc_cidr        = var.vpc_cidr
    public_subnets  = local.public_subnets
    private_subnets = local.private_subnets
    tags            = local.common_tags
    paid_resources  = false
  })

  depends_on = [null_resource.network_topology]
}