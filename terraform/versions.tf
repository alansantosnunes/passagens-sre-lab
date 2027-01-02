terraform {
  required_version = ">= 1.9"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }

  # Em uso real, o state ficaria num bucket S3 com lock (sem DynamoDB):
  # backend "s3" {
  #   bucket       = "meu-bucket-de-state"
  #   key          = "passagens/terraform.tfstate"
  #   region       = "sa-east-1"
  #   use_lockfile = true
  # }
}
