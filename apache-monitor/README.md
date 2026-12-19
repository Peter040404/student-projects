# Apache service monitor
Portfolio reconstruction for Debian or Ubuntu with systemd and Apache2.

Run `bash test.sh` anywhere with Bash to exercise seven scenarios. The test doubles log service calls without changing any services.

On a configured server, `bash apache.sh status` is read-only and exits with the service's status. For example, a monitoring job can check this exit code. With appropriate permissions, `bash apache.sh start` starts an inactive service and `bash apache.sh reload` reloads a running one. Both check configuration first. A failed check blocks the change. No automatic restart or privilege escalation is performed.
