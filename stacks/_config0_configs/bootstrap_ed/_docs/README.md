# Register a host with Config0

`bootstrap_ed` registers the hostname and SSH key name with Config0.
SSM host orders do not need an SSH bootstrap step.

## Variables

### Required Variables
| Name | Description | Default |
|------|-------------|---------|
| hostname | Server hostname | &nbsp; |

### Optional Variables
| Name | Description | Default |
|------|-------------|---------|
| ssh_key_name | SSH key name passed to host registration | `null` |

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
