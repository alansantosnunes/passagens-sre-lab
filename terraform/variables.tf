variable "region" {
  type    = string
  default = "sa-east-1"
}

variable "ambiente" {
  type    = string
  default = "lab"
}

# Modo laboratorio: credenciais falsas e checagens desligadas, para planejar sem conta AWS
variable "offline" {
  type    = bool
  default = true
}

# NAT Gateway cobra por hora e por GB; deixado desligado por padrao
variable "enable_nat" {
  type    = bool
  default = false
}

variable "vpc_cidr" {
  type    = string
  default = "10.20.0.0/16"
}

variable "azs" {
  type    = list(string)
  default = ["sa-east-1a", "sa-east-1b"]
}

variable "public_subnets" {
  type    = list(string)
  default = ["10.20.0.0/24", "10.20.1.0/24"]
}

variable "private_subnets" {
  type    = list(string)
  default = ["10.20.10.0/24", "10.20.11.0/24"]
}
