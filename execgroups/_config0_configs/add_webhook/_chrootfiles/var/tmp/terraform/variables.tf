variable "url" {
  description = "Destination URL for webhook deliveries."
  type        = string
}

variable "insecure_ssl" {
  description = "Set to true to skip TLS certificate verification on delivery."
  type        = bool
  default     = true
}

variable "secret" {
  description = "Shared secret GitHub uses to sign webhook payloads."
  type        = string
  default     = "secret123"
  sensitive   = true
}

variable "active" {
  description = "Enable webhook deliveries."
  type        = bool
  default     = true
}

variable "content_type" {
  description = "Payload format for deliveries: json or form."
  type        = string
  default     = "json"

  validation {
    condition     = contains(["json", "form"], var.content_type)
    error_message = "The content_type must be either 'json' or 'form'."
  }
}

variable "repository" {
  description = "Name of the GitHub repository that sends the events."
  type        = string
  default     = "config0-private-test"
}

variable "events" {
  description = "Comma-separated GitHub event names without spaces."
  type        = string
  default     = "push,pull_request"
}
