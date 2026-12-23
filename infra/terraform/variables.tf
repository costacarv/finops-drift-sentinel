variable "project_name" {
  type        = string
  default     = "sentinel"
  description = "Prefixo de identificação do projeto."
}

variable "environment" {
  type        = string
  default     = "dev"
  description = "Ambiente lógico (dev, staging, prod)."

  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "environment deve ser dev, staging ou prod."
  }
}

variable "vpc_cidr" {
  type        = string
  default     = "10.20.0.0/16"
  description = "Bloco CIDR lógico da VPC para simulação."
}

variable "owner_squad" {
  type        = string
  default     = "platform"
  description = "Squad responsável (usado para FinOps simulado)."
}

variable "cost_center" {
  type        = string
  default     = "CC-104"
  description = "Centro de custo obrigatório para governança."
}

variable "enable_paid_aws_resources" {
  type        = bool
  default     = false
  description = "Mantido em false para impedir NAT Gateway, EIP e recursos cobráveis."

  validation {
    condition     = var.enable_paid_aws_resources == false
    error_message = "Modo Free/Zero-Cost ativo: mantenha enable_paid_aws_resources = false."
  }
}