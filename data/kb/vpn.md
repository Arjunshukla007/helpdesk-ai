# VPN and network troubleshooting

## VPN will not connect

Confirm that the device has a working internet connection and that the VPN client is using the approved server or gateway. Check the displayed error message, account status, multi-factor authentication prompt, and whether the device clock is correct.

Restart the VPN client and reconnect. If the client reports a certificate or authentication error, verify that the certificate is current and that the account is permitted to use the VPN. If name resolution fails after connecting, check the assigned DNS settings and test whether the required internal hostname resolves.

If the connection still fails, record the timestamp, client version, network type, gateway, and exact error message for the support team. Do not share passwords, one-time codes, or private keys in a support ticket.

## Internal websites do not load over VPN

Check whether the VPN connection is active, confirm the expected internal DNS resolver is assigned, and test name resolution for the affected hostname. Compare access to another approved internal resource and escalate with the hostname, timestamp, and error details if the issue persists.
