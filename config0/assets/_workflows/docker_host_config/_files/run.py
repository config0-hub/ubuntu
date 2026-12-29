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

    # instantiate authoring workflow
    workflow = newWorkflow(workflowargs)

    # add default variables
    workflow.parse.add_required(key="hostname",
                                types="str")

    # selects the ssm_ec2_exec_eventbridge install the host order runs through
    workflow.parse.add_required(key="install_name",
                                types="str")

    # add host group
    workflow.add_hostgroups("config0-hub:::ubuntu::docker", "install_docker")

    # Initialize
    workflow.init_variables()
    workflow.init_hostgroups()

    # install docker on the host
    inputargs = {
        "display": True,
        "human_description": f"Install Docker on host {workflow.hostname}",
        "automation_phase": "infrastructure",
        "hostname": workflow.hostname,
        "install_name": workflow.install_name,
        "groups": workflow.install_docker
    }
    workflow.add_groups_to_host(**inputargs)

    return workflow.get_results()
