"""
# Copyright (C) 2025 Gary Leong <gary@config0.com>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

from config0_publisher.terraform import TFConstructor


def run(stackargs):
    """Create an EC2 key pair and register its public key as a GitHub deploy key."""
    stack = newStack(stackargs)
    stack.archive.run_timeout = 900

    stack.parse.add_required(key="repo",
                             tags="upload_key",
                             types="str")

    stack.parse.add_optional(key="name", default='null')

    stack.parse.add_optional(key="key_name",
                             tags="tfvar,db,upload_key",
                             default='null')

    # EC2 stores the private key in Parameter Store in this AWS region.
    stack.parse.add_optional(key="aws_default_region",
                             default="ap-northeast-1",
                             tags="tfvar,db,resource,tf_exec_env",
                             types="str")

    stack.add_execgroup("config0-hub:::aws::ssh_key_pair", "tf_execgroup")
    stack.add_substack("config0-hub:::config0_core::tf_executor")
    stack.add_substack("config0-hub:::github::github_ssh_upload")

    stack.init_variables()
    stack.init_execgroups()
    stack.init_substacks()

    if not stack.get_attr("key_name") and stack.get_attr("name"):
        stack.set_variable("key_name",
                           stack.name,
                           tags="tfvar,db,upload_key",
                           types="str")

    if not stack.get_attr("key_name"):
        msg = "key_name or name variable has to be set"
        raise Exception(msg)

    # Request Ed25519 instead of the EC2 default key type.
    stack.set_variable("key_type", "ed25519", tags="tfvar", types="str")

    # Record the SSM path, not the private key.
    tf = TFConstructor(stack=stack,
                       provider="aws",
                       execgroup_name=stack.tf_execgroup.name,
                       tf_runtime="tofu:1.13.11",
                       resource_name=stack.key_name,
                       resource_type="ssh_key_pair")

    tf.include(keys=["key_name",
                     "key_pair_id",
                     "public_key",
                     "private_key_ssm_path"])

    stack.tf_executor.insert(display=True, **tf.get())

    # github_ssh_upload checks the public_key input variable before the ssh_key_pair record.
    arguments = stack.get_tagged_vars(tag="upload_key", output="dict")

    human_description = f"pubkey {stack.key_name} to {stack.repo}"
    inputargs = {"arguments": arguments,
                 "automation_phase": "infrastructure",
                 "human_description": human_description}

    stack.github_ssh_upload.insert(display=True, **inputargs)

    return stack.get_results()
