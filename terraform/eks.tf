locals {
  # Sem NAT, os nos ficam nas subnets publicas (senao nao teriam saida para a internet)
  node_subnet_ids = var.enable_nat ? aws_subnet.private[*].id : aws_subnet.public[*].id
}

resource "aws_eks_cluster" "main" {
  name     = "passagens-${var.ambiente}"
  role_arn = aws_iam_role.cluster.arn
  version  = var.kubernetes_version

  vpc_config {
    subnet_ids              = concat(aws_subnet.public[*].id, aws_subnet.private[*].id)
    endpoint_private_access = true
    endpoint_public_access  = true # em producao, restringir com public_access_cidrs
  }

  access_config {
    authentication_mode = "API" # acesso via access entries do EKS
  }

  # Logs do plano de controle (api, audit...) geram custo no CloudWatch: desligados no lab
  depends_on = [aws_iam_role_policy_attachment.cluster]
}

resource "aws_eks_node_group" "main" {
  cluster_name    = aws_eks_cluster.main.name
  node_group_name = "principal"
  node_role_arn   = aws_iam_role.node.arn
  subnet_ids      = local.node_subnet_ids
  instance_types  = var.node_instance_types
  capacity_type   = var.node_capacity_type

  scaling_config {
    desired_size = var.node_count
    min_size     = 1
    max_size     = var.node_count + 2
  }

  update_config {
    max_unavailable = 1
  }

  depends_on = [aws_iam_role_policy_attachment.node]
}
