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
    hostname = wf.required("hostname", types="str")

    # selects the ssm_ec2_exec_eventbridge install the host order runs through
    install_name = wf.required("install_name", types="str")

    # add host group
    wf.add_hostgroups("config0-hub:::ubuntu::docker", "install_docker")

    # install docker on the host
    inputargs = {
        "display": True,
        "human_description": f"Install Docker on host {hostname}",
        "automation_phase": "infrastructure",
        "hostname": hostname,
        "install_name": install_name,
        "groups": wf.install_docker
    }
    wf.add_groups_to_host(**inputargs)
