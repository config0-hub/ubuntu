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

def run(workflowargs):
    """Create and bootstrap an EC2 server instance."""

    # instantiate workflow
    workflow = newWorkflow(workflowargs)

    # Add default variables
    workflow.parse.add_required(key="hostname",
                                tags="server,bootstrap",
                                types="str")

    workflow.parse.add_required(key="ssh_key_name",
                                tags="server,bootstrap",
                                types="str")

    workflow.parse.add_required(key="aws_default_region",
                                default="us-east-1",
                                tags="server",
                                types="str")

    workflow.parse.add_required(key="bootstrap_for_exec",
                                types="bool",
                                default="true")

    workflow.parse.add_optional(key="sg_id",
                                tags="server",
                                types="str")

    workflow.parse.add_optional(key="security_group_ids",  # csv format
                                tags="server",
                                types="str")

    workflow.parse.add_optional(key="subnet_ids",
                                tags="server",
                                types="str")

    # instance profile
    workflow.parse.add_optional(key="iam_instance_profile",
                                tags="server",
                                types="str")

    # SSM executor installation: the profile and the target tag that let
    # host orders run on the server.
    workflow.parse.add_optional(key="instance_profile_name",
                                tags="server",
                                types="str")

    workflow.parse.add_optional(key="managed_tag_key",
                                tags="server",
                                types="str")

    workflow.parse.add_optional(key="managed_tag_value",
                                tags="server",
                                types="str")

    # ami info
    workflow.parse.add_optional(key="ami",
                                tags="server",
                                types="str")

    workflow.parse.add_optional(key="ami_filter",
                                tags="server",
                                types="str")

    workflow.parse.add_optional(key="ami_owner",
                                tags="server",
                                types="str")

    workflow.parse.add_optional(key="instance_type",
                                tags="server",
                                types="str",
                                default="t3.micro")

    workflow.parse.add_optional(key="disksize",
                                tags="server",
                                types="int",
                                default="20")

    workflow.parse.add_optional(key="disktype",
                                tags="server",
                                types="str")

    # extra disk
    workflow.parse.add_optional(key="volume_name",
                                tags="server",
                                types="str")

    workflow.parse.add_optional(key="volume_size",
                                tags="server",
                                types="str")

    # tags and labels
    workflow.parse.add_optional(key="cloud_tags_hash",
                                tags="server",
                                types="str")

    # Add subworkflows
    workflow.add_subworkflow("config0-hub:::ubuntu::bootstrap_ed")
    workflow.add_subworkflow("config0-hub:::aws::aws_ec2_server")  # use terraform

    # init the workflow namespace
    workflow.init_variables()
    workflow.init_subworkflows()

    arguments = workflow.get_tagged_vars(tag="server",
                                         output="dict")

    human_description = "Instruction: Creates a Server on Ec2"
    inputargs = {
        "arguments": arguments,
        "automation_phase": "infrastructure",
        "human_description": human_description
    }

    workflow.aws_ec2_server.insert(display=None,
                                   **inputargs)

    # this will register server as a host for remote execution
    if workflow.get_attr("bootstrap_for_exec"):
        # Call to bootstrap_ed to config0
        arguments = workflow.get_tagged_vars(tag="bootstrap",
                                             output="dict")

        inputargs = {
            "arguments": arguments,
            "automation_phase": "infrastructure",
            "human_description": "Bootstraps host to Jiffy database"
        }

        workflow.bootstrap_ed.insert(display=None,
                                     **inputargs)

    return workflow.get_results()
