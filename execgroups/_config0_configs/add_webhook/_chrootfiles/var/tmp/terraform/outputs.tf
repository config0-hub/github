output "webhook_id" {
  description = "GitHub repository webhook ID."
  value       = github_repository_webhook.default.id
}

output "etag" {
  description = "ETag GitHub returns for the webhook."
  value       = github_repository_webhook.default.etag
}

output "events" {
  description = "GitHub events that trigger deliveries."
  value       = github_repository_webhook.default.events
}

output "url" {
  description = "Destination URL for webhook deliveries."
  value       = github_repository_webhook.default.configuration[0].url
  sensitive   = true
}

output "repository" {
  description = "Name of the repository that sends the events."
  value       = github_repository_webhook.default.repository
}
