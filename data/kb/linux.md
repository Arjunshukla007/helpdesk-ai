# Linux server troubleshooting

## Linux server disk is full

Check filesystem usage with `df -h` and inode usage with `df -i`. Identify large directories with `du -xhd1 /var 2>/dev/null | sort -h` or inspect the relevant application data directory. Check system and application logs for unexpectedly large files.

Do not delete files blindly from system directories. Identify the owning service and determine whether a file is safe to rotate, truncate, archive, or remove. For systemd journal logs, inspect usage with `journalctl --disk-usage` and follow the organization's retention policy before vacuuming old logs.

After cleanup, run `df -h` again and monitor the filesystem to confirm that usage remains stable. If the disk fills repeatedly, check log rotation, temporary-file cleanup, application retention, and available storage capacity.

## Linux service is not starting

Check service state with `systemctl status SERVICE_NAME` and inspect recent logs with `journalctl -u SERVICE_NAME -n 100 --no-pager`. Review configuration syntax, file permissions, dependencies, and port conflicts before restarting the service.
