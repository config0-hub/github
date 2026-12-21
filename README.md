# Config0 GitHub stacks

`github_webhook` subscribes a URL to repository events. `github_ssh_upload`
registers a public key as a deploy key. `new_github_ssh_key` creates an EC2
key pair before calling `github_ssh_upload`.
