# ruleid: AIK_missing_owner_reference_in_AMI
data "aws_ami" "test" {
  most_recent = true
  filter {
    name   = "name"
    values = ["test-*"]
  }

  tags = module.meta.tags
}