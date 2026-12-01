terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "eu-west-1"
}

resource "aws_iam_account_password_policy" "org" {
  minimum_password_length        = 14
  password_reuse_prevention      = 24
  require_lowercase_characters   = true
  require_uppercase_characters   = true
  require_numbers                = true
  require_symbols                = true
  allow_users_to_change_password = true
}

resource "aws_iam_policy" "ops_admin" {
  name        = "ops-admin"
  description = "Operations team policy"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject", "s3:ListBucket"]
      Resource = [
        "arn:aws:s3:::nimbuspay-cloudtrail-logs",
        "arn:aws:s3:::nimbuspay-cloudtrail-logs/*"
      ]
    }]
  })
}

resource "aws_security_group" "bastion" {
  name        = "bastion-sg"
  description = "Bastion access"
  vpc_id      = "vpc-0123456789abcdef0"

  ingress {
    description = "SSH"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.0.0/16"]
  }

  egress {
    description = "All outbound"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_kms_key" "logs" {
  description         = "CloudTrail log encryption"
  enable_key_rotation = true
}

resource "aws_s3_bucket" "trail" {
  tags = {
    DataClassification = "confidential"
  }

  bucket = "nimbuspay-cloudtrail-logs"
}

resource "aws_s3_bucket_public_access_block" "trail" {
  bucket                  = aws_s3_bucket.trail.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_cloudtrail" "main" {
  name                       = "nimbuspay-trail"
  s3_bucket_name             = aws_s3_bucket.trail.id
  is_multi_region_trail      = true
  enable_log_file_validation = true
  kms_key_id                 = aws_kms_key.logs.arn
}

resource "aws_ebs_volume" "data" {
  tags = {
    DataClassification = "confidential"
  }

  availability_zone = "eu-west-1a"
  size              = 50
  encrypted         = true
}
