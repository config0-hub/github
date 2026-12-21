# Output variables to provide information about the created deploy key
output "etag" {
  description = "ETag GitHub returns for the deploy key."
  value       = github_repository_deploy_key.default.etag
}

output "repository" {
  description = "Name of the repository that grants access to the key."
  value       = github_repository_deploy_key.default.repository
}

output "title" {
  description = "Deploy key title in GitHub."
  value       = github_repository_deploy_key.default.title
}
