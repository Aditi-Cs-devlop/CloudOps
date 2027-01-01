terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

resource "local_file" "cloudops_intro" {
  filename = "${path.module}/cloudops.txt"

  content = <<-EOT
    Welcome to CloudOps!

    Infrastructure as Code using Terraform.
    Project: End-to-End DevOps Automation
    Status: Learning Terraform
  EOT
}
