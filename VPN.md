![Linux](img/linux-working.png) ![macOS](img/macos-unknown.png) ![Help wanted](img/help-wanted.png)

- Last modified: ons jun 04, 2025  10:51
- Sign: JN
- Tested on: Xubuntu 22.04
- Solved: Yes

To access computers behind the NRM firewall from outside, the museum now (Nov
2022) offer VPN-access for Linux users. The requirement is that the software
FortiClient VPN (v7.2.8) is used.

## Install FortiClient

**Note:** The current installation of FortiNet installs the software as
a service. I have not (yet) managed to set this up to easily start and stop
the service whenever the VPN application is needed (i.e., not having FortiClient
running all the time). Any help is most appreciated.

**UPDATE** The installation procedure described below will *not* install the
version NRM have purchased a license for (hence, it will only work for a trial
period!). You need version 7.2.8, which you will get from NRM-IT.

For the .deb file you get from NRM-IT, you can install it using

    $ sudo apt remove --purge forticlient
    $ sudo apt install ./forticlient_7.2.8.0926_amd64.deb

0. Read the **UPDATE** above.

1. Install the gpg key:

        $ wget -O - https://repo.fortinet.com/repo/forticlient/7.2/debian/DEB-GPG-KEY | \
              gpg --dearmor | \
              sudo tee /usr/share/keyrings/repo.fortinet.com.gpg

2. Create /etc/apt/sources.list.d/repo.fortinet.com.list with the following content:

        deb [arch=amd64 signed-by=/usr/share/keyrings/repo.fortinet.com.gpg] https://repo.fortinet.com/repo/forticlient/7.2/debian/ stable non-free

3. Update package lists:

        $ sudo apt update

4. Install FortiClient:

        $ sudo apt install forticlient

## Configure the NRM connection

After successful installation, I recommend opening the forticlient desktop
widget. If you can't locate it, try starting it (as non root) using
`/opt/forticlient/start-fortitray-launcher.sh`.

Under the tab "ZERO TRUST TELEMETRY", put in `nrmfortinetems.nrm.se` (as IP)
and then click `Connect`.

There after, visit the tab "REMOTE ACCESS", and configure a new connection:

The name of the NRM VPN is `NRM VPN 2023` with the following fortinet vpn
client  configuration:

    VPN: NRM VPN 2023
      Remote Gateway: vpn.nrm.se:443/itstest
      Client Certificate: None
      Authentication: Prompt on login
      Single Sign On (SSO) for VPN Tunnel: Disabled
      Auto Connect: Disabled
      Always Up: Disabled
      Save Password: Disabled

To start the configuration (interactive):

    $ forticlient vpn edit 'NRM VPN 2023'

## Connect to "NRM NPN 2023"

Connection to the "NRM NPN 2023" service can now be done
with your NRMUSER and NRMPASSWORD.

To connect from command line:

    $ forticlient vpn connect 'NRM NPN 2023' -u NRMUSER

Provide your NRMPASSWORD and answer 'y' to accept connection to an untrusted server.

To disconnect:

    $ forticlient vpn disconnect

The start/stop functionality could be wrapped in a script.
See example here:
[FortiClientVPN](https://gist.github.com/nylander/d58a9d4e1678f6aeb6632040d1d0abb3).

## Notes on the installation

**Update Jan 2024**: For my current installation (forticlient 7.2.4.0809),
I have not been able to easily stop and start the daemon as described below.
Help solving this is highly appreciated.

(*Old info below*)

The forticlient installation also installs a daemon which will start after boot
up, and continue running in the background. If you only need the VPN-client on
occasions, having the daemon running may not be desired. If you want to stop
the daemon, run

    $ sudo systemctl stop forticlient-scheduler

To start again:

    $ sudo systemctl start forticlient-scheduler

To disable starting forticlient after reboot:

1. Comment out the command (edit and add an `#` in front of the line) in file
   `/opt/forticlient/start-fortitray-launcher.sh`
2. `sudo systemctl disable forticlient-scheduler`

After step 1 and 2 above, forticlient daemon will not start after reboot. To
start the VPN client however, you first need to start the daemon, then the
client:

    $ sudo systemctl start forticlient-scheduler
    $ forticlient

## Links

- <https://docs.fortinet.com/document/forticlient/7.2.4/linux-release-notes/213138/install-forticlient-linux-from-repo-fortinet-com>
- <https://repo.fortinet.com/>

## Files

- `~/.config/FortiClient`
