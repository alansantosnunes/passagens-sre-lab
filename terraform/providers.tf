provider "aws" {
  region = var.region

  # Modo laboratorio (offline = true): nada chega a AWS
  access_key                  = var.offline ? "mock" : null
  secret_key                  = var.offline ? "mock" : null
  skip_credentials_validation = var.offline
  skip_requesting_account_id  = var.offline
  skip_metadata_api_check     = var.offline

  default_tags {
    tags = {
      projeto        = "passagens-sre-lab"
      ambiente       = var.ambiente
      gerenciado_por = "terraform"
    }
  }
}
