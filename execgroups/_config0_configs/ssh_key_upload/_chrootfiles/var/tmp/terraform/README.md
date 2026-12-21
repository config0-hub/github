# GitHub deploy key

This module grants an SSH key access to one GitHub repository. The key can
read the repository by default. Set `read_only` to `false` to allow pushes.

## Requirements

- OpenTofu >= 1.8.0
- GitHub Provider ~> 5.0
- A GitHub token with permission to add deploy keys. The `github_ssh_upload` stack sets `GITHUB_TOKEN` for the provider.

## Usage

```hcl
module "github_deploy_key" {
  source          = "./path/to/module"
  key_name        = "my-deploy-key"
  public_key_hash = filebase64("${path.module}/deploy_key.pub")
  repository      = "my-repository"
  read_only       = true
}
```

## Input Variables

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| key_name | The title of the deploy key to be created | string | n/a | yes |
| public_key_hash | Base64-encoded SSH public key text, not a digest | string | n/a | yes |
| read_only | Determines if the deploy key has read-only access or read-write access | bool | `true` | no |
| repository | The GitHub repository where the deploy key will be added | string | `"config0-private-test"` | no |

## Outputs

| Name | Description |
|------|-------------|
| etag | The ETag of the deploy key resource |
| repository | The name of the repository where the deploy key was added |
| title | The title/name of the deploy key |

## Key format

The example reads `deploy_key.pub` next to the calling module. `filebase64`
encodes the file once. The module decodes `public_key_hash` before sending
the public key to GitHub. Keep the private key out of the repository.

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
