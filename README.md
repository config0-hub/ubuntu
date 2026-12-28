# Config0 Ubuntu workflows

`ec2_ubuntu` creates an EC2 instance. By default, `bootstrap_ed` registers the
host with Config0. Set `bootstrap_for_exec` to `false` to skip registration.

`docker_host_config` sends the Docker installation order through the SSM
executor named by `install_name`.
