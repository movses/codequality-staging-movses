data "aws_ami" "test" {
  most_recent = true
  filter {
    name   = "name"
    values = ["test-*"]
  }

  tags = module.meta.tags
}