# GitHub repository webhook

GitHub sends selected repository events to `url`. The stack reads the token
from `github_token`, `GITHUB_TOKEN` or the base64-encoded `github_token_hash`
input variable, in that order.

## Variables

### Required
| Name | Description | Default |
|------|-------------|---------|
| name | Config0 resource name for the webhook | &nbsp; |
| url | Webhook destination URL | &nbsp; |
| repo | GitHub repository name | &nbsp; |

### Optional
| Name | Description | Default |
|------|-------------|---------|
| secret | Shared secret for signing payloads. Unset, each run sends GitHub a new secret that Config0 does not show. Set it yourself if the receiver checks signatures | `_random` |
| insecure_ssl | Skip TLS certificate verification. Set to `false` to verify the certificate. | `true` |
| active | Enable deliveries | `true` |
| content_type | Payload format, `json` or `form` | `json` |
| events | Comma-separated event names without spaces | `push,pull_request` |

## Dependencies

### Substacks
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::github::add_webhook](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/github/add_webhook/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
