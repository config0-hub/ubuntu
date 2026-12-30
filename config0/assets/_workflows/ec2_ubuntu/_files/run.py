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

def run(wf):
    """Create and bootstrap an EC2 server instance."""

    wf.required("hostname", tags="server,bootstrap", types="str")
    wf.required("ssh_key_name", tags="server,bootstrap", types="str")
    wf.required("aws_default_region", default="us-east-1", tags="server", types="str")
    wf.required("bootstrap_for_exec", types="bool", default="true")
    wf.optional("sg_id", tags="server", types="str")
    wf.optional("security_group_ids", tags="server", types="str")  # csv format
    wf.optional("subnet_ids", tags="server", types="str")

    # instance profile
    wf.optional("iam_instance_profile", tags="server", types="str")

    # SSM executor installation: the profile and the target tag that let
    # host orders run on the server.
    wf.optional("instance_profile_name", tags="server", types="str")
    wf.optional("managed_tag_key", tags="server", types="str")
    wf.optional("managed_tag_value", tags="server", types="str")

    # ami info
    wf.optional("ami", tags="server", types="str")
    wf.optional("ami_filter", tags="server", types="str")
    wf.optional("ami_owner", tags="server", types="str")
    wf.optional("instance_type", tags="server", types="str", default="t3.micro")
    wf.optional("disksize", tags="server", types="int", default="20")
    wf.optional("disktype", tags="server", types="str")

    # extra disk
    wf.optional("volume_name", tags="server", types="str")
    wf.optional("volume_size", tags="server", types="str")

    # tags and labels
    wf.optional("cloud_tags_hash", tags="server", types="str")

    # Add subworkflows
    wf.add_subworkflow("config0-hub:::ubuntu::bootstrap_ed")
    wf.add_subworkflow("config0-hub:::aws::aws_ec2_server")  # use terraform

    arguments = wf.get_tagged_vars(tag="server", output="dict")

    human_description = "Instruction: Creates a Server on Ec2"
    inputargs = {
        "arguments": arguments,
        "automation_phase": "infrastructure",
        "human_description": human_description
    }

    wf.workflows.aws_ec2_server.insert(display=None, **inputargs)

    # this will register server as a host for remote execution
    if wf.get_attr("bootstrap_for_exec"):
        # Call to bootstrap_ed to config0
        arguments = wf.get_tagged_vars(tag="bootstrap", output="dict")

        inputargs = {
            "arguments": arguments,
            "automation_phase": "infrastructure",
            "human_description": "Bootstraps host to Jiffy database"
        }

        wf.workflows.bootstrap_ed.insert(display=None, **inputargs)
