![Linux](img/linux-not-working.png) ![macOS](img/macos-not-working.png) ![Help wanted](img/help-wanted.png)

- Last modified: mån maj 04, 2020  05:34
- Sign: JN
- Tested on: Xubuntu
- Solved: **No**

There is currently a "VPN-solution" for employees at NRM to get access to the
NRM Windows system from outside the NRM. This will allow for safe connection
and access to files normally accessible from the NRM Windows platform behind
the NRM firewall.

Unfortunately, the VPN-solution does not include macos or Linux users.

As an alternative, NRM-IT offers a "remote desktop solution", where a user of
an alternative desktop OS can start a virtual, remote, desktop running 
MS Windows behind the NRM firewall.

In order for this to work for macos users, they need to install [Microsoft
Remote Desktop for
Mac](https://www.techspot.com/downloads/4698-microsoft-remote-desktop-for-mac.html),
and after installation point your browser to

[https://vpn.nrm.se/home](https://vpn.nrm.se/home)

where you login using your NRM credentials. This will give you access to a
remote Windows desktop running the NRM Windows version (Windows Server 2012).

Note that when you run a remote desktop, you cannot, for example, do things
like using "drag-and-drop" to copy files from and to shared folders on NRM.
You simply run another computer behind the NRM firewall from home.

For file transfers across the firewall, you need to use other ways (e.g.
[SSH](SSH). See also [Shared-Windows-Drives](Shared-Windows-Drives)).


### Connect to NRM Windows using a Remote Desktop in your Web browser

The remote desktop solution seems to work on Linux as well, and without having
to actively install separate software (see **Note**)!

1. Point your web browser to
   [https://vpn.nrm.se/home](https://vpn.nrm.se/home),
2. Enter your `NRMUSERNAME` and `NRMPASSWORD`. Upon successful login, you have
   now entered the "SSL-VPN Portal".
3. Click on the "Remote Desktop" bookmark.
4. Enter your `NRMUSERNAME` and `NRMPASSWORD`


### Browse Shared Windows Folders (e.g., "X:" and "Y:") in your Web browser

**Update tor 30 Apr 2020:** Unfortunately, NRM-IT decided to prevent users
from using this functionality described in the section below.

~With the new SSL-VPN Portal, you can now access files on the shared NRM-Windows
partitions (e.g. **X:**, and **Y:**).  See [Shared Windows
Drives](Shared-Windows-Drives) for more information.~


**Note:** Currently I do not know exactly which Linux programs that are
necessary for the connection to work. I tried it on two standard machines
(running Xubuntu 18.04), and with Chrome (v.80.0.3987.149), Chromium
(v.80.0.3987.87), and Firefox (v.74.0). Notes on the exact setup are still to
be provided.

**Note 2:** To be able to work remotely (without the need of a VPN), there is
already a working [SSH solution](SSH).

**Detailed descriptions on the minimal Linux setup are most welcome.**

