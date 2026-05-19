variable "aws_region" {
  default = "us-east-1"
}

variable "instance_type" {
  default = "t2.micro"
}

variable "key_name" {
  default = "hobby-key-new"
}

variable "groq_api_key" {
  sensitive = true
}