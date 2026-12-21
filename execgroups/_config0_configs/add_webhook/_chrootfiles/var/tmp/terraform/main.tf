resource "github_repository_webhook" "default" {
  repository = var.repository
  active     = var.active
  events     = split(",", var.events)

  configuration {
    url          = var.url
    content_type = var.content_type
    secret       = var.secret
    insecure_ssl = var.insecure_ssl
  }
}
