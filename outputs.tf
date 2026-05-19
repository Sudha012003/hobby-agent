output "public_ip" {
  value = aws_instance.hobby_server.public_ip
}

output "instance_id" {
  value = aws_instance.hobby_server.id
}

output "backend_url" {
  value = "http://${aws_instance.hobby_server.public_ip}:8000"
}

output "docs_url" {
  value = "http://${aws_instance.hobby_server.public_ip}:8000/docs"
}

output "ssh_command" {
  value = "ssh -i hobby-key.pem ubuntu@${aws_instance.hobby_server.public_ip}"
}