# Terraform: rede, IAM e EKS (somente plan)

Laboratório sem conta AWS: o provider usa credenciais falsas (`offline = true`),
então `terraform plan` funciona sem criar nada. **Não rodar `terraform apply`.**

    cd terraform
    terraform init
    terraform validate
    terraform plan                       # NAT desligado (padrão)
    terraform plan -var enable_nat=true  # com NAT: nós nas subnets privadas

Decisões de custo: NAT Gateway desligado por padrão; node group em Spot.
Ficou de fora de propósito: OIDC/IRSA e add-ons do cluster (exigem conta e rede).
Em uso real: state remoto em S3 com lock (bloco comentado em `versions.tf`)
e `kubernetes_version` fixada.
