![Linux](img/linux-working.png) ![macOS](img/macos-unknown.png) ![Help wanted](img/help-wanted.png)

- Last modified: tis okt 28, 2025  02:17
- Sign: JN
- Tested on: Xubuntu 24.04
- Solved: Yes

## Use VPN with 2-factor authentication to access NRM from outside

To access computers behind the NRM firewall from outside, the museum (since Nov
2022) offer VPN-access for Linux users. The requirement is that a specific
version of the software FortiClient VPN is used.

Authentication for the VPN connection is made by using the software [FortiToken
Mobile](https://www.fortinet.com/products/identity-access-management/fortitoken).

Here we describe the [installation](#install-fortitoken-mobile) and
[configuration](#configure-fortitoken-mobile) of the multi-factor software
FortiToken Mobile, and the [installation](#install-forticlient-vpn),
[configuration](#configure-the-nrm-connection), and [use](#connect-to-nrm-vpn)
of the FortiClient VPN software to connect to NRM.

## Install FortiToken Mobile

The software FortiToken Mobile is already installed on mobile devices provided
by `NRM-IT`. It can also be installed as a mobile app from, for example, [Google
Play](https://play.google.com/store/apps/details?id=com.fortinet.android.ftm)
or [App Store](https://apps.apple.com/us/app/fortitoken-mobile/id500007723).

## Configure FortiToken Mobile

You need a personal setup for the configuration. This is done by asking
`NRM-IT` for a QR-code provided to you by e-mail.  Once you receive the QR
code, scan it using the mobile app (you probably need to say OK for the app to
use the camera etc). This would complete the set up with NRM.

## Using FortiToken Mobile

After successful installation and configuration of FortiToken Mobile --- and
after the installation of FortiClient VPN (see below) --- the software will be
used to provide "the second" authentication for the VPN connection. In
practice, when you login with FortiClient VPN, the FortiToken app automatically
opens up with the option to **Approve** the connection. Once you approve, the
VPN connection proceeds.

## Install FortiClient VPN

**Note:** The connection to NRM requires a specific version of the FortiClient
software -- which you will get from `NRM-IT`. Hence, the free version from
fortinet.com can **not** be used.

*Current (Okt 2025) version: `7.2.8.0926`*

Ask `NRM-IT` for the install file (.deb), place it in your `/tmp` folder and

    $ sudo apt remove --purge forticlient
    $ sudo apt install /tmp/forticlient_7.2.8.0926_amd64.deb

### Notes on the installation

The forticlient installation also installs a daemon which will start after boot
up, and continue running in the background. If you only need the VPN-client on
occasions, having the daemon running may not be desirable.

For previous versions, I did manage to create a start/stop script that also
shut down the deamon. For the current version (7.2.8) in combination with
Ubuntu 24.04, this is yet to be accomplished. **Help in this matter is highly
appreciated.**

## Configure the NRM connection

After successful installation, I recommend opening the forticlient desktop
widget. If you can't locate it, try starting it (as non root) using
`/opt/forticlient/start-fortitray-launcher.sh`.

Under the tab "ZERO TRUST TELEMETRY", put in `nrmfortinetems.nrm.se` (as IP)
and then click `Connect`.

There after, visit the tab "REMOTE ACCESS", and configure a new connection:

The name of the NRM VPN is "NRM VPN 2023" with the following fortinet vpn
client configuration:

    VPN: NRM VPN 2023
      Remote Gateway: vpn.nrm.se:443/itstest
      Client Certificate: None
      Authentication: Prompt on login
      Single Sign On (SSO) for VPN Tunnel: Disabled
      Auto Connect: Disabled
      Always Up: Disabled
      Save Password: Disabled

Alternatively, one can start the (interactive) configuration from command line:

    $ forticlient vpn edit 'NRM VPN 2023'

## Connect to NRM VPN

Provided that you installed and configure both FortiToken Mobile and
FortiClient VPN, a connection to the "NRM NPN 2023" service can now be done
with your `NRMUSERNAME` and `NRMPASSWORD`, followed by authentication from your
mobile device.

To connect from command line:

    $ forticlient vpn connect 'NRM VPN 2023' -u NRMUSERNAME

Provide your `NRMPASSWORD` (and answer 'y' if asked to accept connection to an
untrusted server).

The FortiToken Mobile app will now open up and ask you to **Approve** the
connection.  You should not need to manually enter the numerical string
provided by the mobile app --- just wait a few moments and you will be logged
in.

To disconnect:

    $ forticlient vpn disconnect

Note, after disconnection, you will see a (non-harmful) message saying
`Notification: Error: Can not connect to VPN server`.

**The start/stop functionality could be wrapped in a script.**
See example here:
[https://gist.github.com/nylander/d58a9d4e1678f6aeb6632040d1d0abb3](https://gist.github.com/nylander/d58a9d4e1678f6aeb6632040d1d0abb3).

## Links

- <https://docs.fortinet.com/document/forticlient/7.2.4/linux-release-notes/912707/installing-forticlient-linux>
- <https://repo.fortinet.com/>

## Files

- `~/.config/FortiClient`
