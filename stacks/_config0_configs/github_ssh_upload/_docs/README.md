# Upload a GitHub deploy key

Supply `repo` and either `key_name` or `name`. The stack prefers `key_name`.
It reads the GitHub token from `github_token`, `GITHUB_TOKEN` or the
base64-encoded `github_token_hash` input variable, in that order.

The stack checks `public_key_hash`, then the `public_key` argument, then the
base64-encoded `public_key` input variable. If none is set, it looks up one
`ssh_key_pair` with the chosen name in the target AWS account.

## Variables

### Required
| Name | Description | Default |
|------|-------------|---------|
| repo | GitHub repository name | &nbsp; |

### Optional
| Name | Description | Default |
|------|-------------|---------|
| key_name | GitHub deploy key title and name for the `ssh_key_pair` lookup | `None` |
| name | Alternative name for the key_name | `None` |
| public_key_hash | Base64-encoded SSH public key, not a digest | `None` |
| public_key | Plain SSH public key text | `None` |
| read_only | Restrict access to reads. Set to `false` to allow pushes. | `true` |

## Dependencies

### Substacks
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::github::ssh_key_upload](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/github/ssh_key_upload/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
