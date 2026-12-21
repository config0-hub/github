# GitHub repository webhook

GitHub sends the selected repository events to `url`. Supply a unique signing
secret and set `insecure_ssl` to `false` to verify the receiver's TLS certificate.

## Requirements

- OpenTofu >= 1.8.0
- GitHub Provider >= 5.0.0
- A GitHub token with permission to create repository webhooks. The `github_webhook` stack sets `GITHUB_TOKEN` for the provider.

## Usage

```hcl
module "github_webhook" {
  source = "./path/to/module"

  repository   = "my-repo"
  url          = "https://webhook.example.com/endpoint"
  events       = "push,pull_request"
  secret       = var.webhook_secret
  insecure_ssl = false
  content_type = "json"
}
```

## Variables

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| url | The URL to which the payloads will be delivered | string | n/a | yes |
| repository | The name of the GitHub repository to add the webhook to | string | `"config0-private-test"` | no |
| events | Comma-separated list of GitHub events to trigger the webhook | string | `"push,pull_request"` | no |
| secret | Secret key used to sign the webhook payload | string | `"secret123"` | no |
| content_type | The content type for the payload (json or form) | string | `"json"` | no |
| insecure_ssl | Skip TLS certificate verification | bool | `true` | no |
| active | Whether the webhook is active | bool | `true` | no |

## Outputs

| Name | Description |
|------|-------------|
| webhook_id | The ID of the created webhook |
| etag | The ETag of the webhook |
| events | Set of GitHub events that trigger deliveries |
| url | The URL of the webhook (sensitive) |
| repository | The repository where the webhook is installed |

## Notes

The module splits `events` at commas without trimming spaces. Use `push,pull_request`,
not `push, pull_request`. The output does not preserve the input order.

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
