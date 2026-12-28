# Create an Ubuntu EC2 instance

`ec2_ubuntu` calls `aws_ec2_server` to create the instance. By default it then
calls `bootstrap_ed` to register the host with Config0.
Set `bootstrap_for_exec` to `false` to skip registration.

Host orders, such as `docker_host_config`, run on the server through SSM. They
need `instance_profile_name`, `managed_tag_key` and `managed_tag_value` from the
SSM executor installation. Supply the two managed tag arguments together.
Without them the server is made, but every host order on it fails.

## Variables

### Required Variables

| Name | Description | Default |
|------|-------------|---------|
| hostname | Server hostname | &nbsp; |
| ssh_key_name | EC2 key pair name | &nbsp; |

### Optional Variables

| Name | Description | Default |
|------|-------------|---------|
| aws_default_region | AWS region for the instance | `us-east-1` |
| bootstrap_for_exec | Run `bootstrap_ed` after instance creation | `true` |
| sg_id | Security group ID | &nbsp; |
| security_group_ids | Comma-separated security group IDs | &nbsp; |
| subnet_ids | Comma-separated subnet IDs | &nbsp; |
| iam_instance_profile | IAM instance profile | &nbsp; |
| instance_profile_name | Profile name from the SSM executor installation. Use it or `iam_instance_profile`, not both | &nbsp; |
| managed_tag_key | SSM executor's target tag key | &nbsp; |
| managed_tag_value | Matching target tag value | &nbsp; |
| ami | AMI ID | &nbsp; |
| ami_filter | AMI filter criteria | &nbsp; |
| ami_owner | AMI owner ID | &nbsp; |
| instance_type | EC2 instance type | `t3.micro` |
| disksize | Disk size in GiB | `20` |
| disktype | Root disk type | &nbsp; |
| volume_name | Storage volume name | &nbsp; |
| volume_size | Storage volume size (GiB) | &nbsp; |
| cloud_tags_hash | Resource tags for cloud provider | &nbsp; |

To request an extra volume, supply both `volume_name` and `volume_size`.
If either is missing, no extra volume is made.

## Dependencies

### Subworkflows
- [config0-hub:::ubuntu::bootstrap_ed](https://api-app.config0.com/web_api/v1.0/stacks/config0-hub/bootstrap_ed)
- [config0-hub:::aws::aws_ec2_server](https://api-app.config0.com/web_api/v1.0/stacks/config0-hub/aws_ec2_server)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
</pre>
