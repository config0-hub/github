# Input variables
variable "key_name" {
  description = "Title to display for the deploy key in GitHub."
  type        = string

  validation {
    condition     = length(var.key_name) > 0
    error_message = "The key_name value must not be empty."
  }
}

variable "public_key_hash" {
  description = "Base64-encoded SSH public key, not a digest."
  type        = string
  sensitive   = true

  validation {
    condition     = length(var.public_key_hash) > 0
    error_message = "The public_key_hash value must not be empty."
  }
}

variable "read_only" {
  description = "Restrict the deploy key to read access. Set to false to allow pushes."
  type        = bool
  default     = true
}

variable "repository" {
  description = "Name of the GitHub repository that grants access to the key."
  type        = string
  default     = "config0-private-test"
}
