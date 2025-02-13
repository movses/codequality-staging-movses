data "aws_ami" "airbyte" {
  most_recent = true
  filter {
    name   = "name"
    values = ["airbyte-configured-*"]
  }

  tags = module.meta.tags
}