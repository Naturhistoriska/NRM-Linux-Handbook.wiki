![Linux](img/linux-working.png) ![macOS](img/macos-working.png) ![Help wanted](img/help-wanted.png)

- Last modified: Thu Mar 19, 2020  10:24AM
- Sign: JN
- Tested on: Xubuntu
- Solved: Yes

There is currently a "VPN-solution" for employees at NRM to get access to the
NRM Windows system from outside the NRM. This will allow for safe connection
and access to files normally accessible from the NRM Windows platform behind
the NRM firewall.

For macOS users, NRM IT provides a "Remote Desktop"-solution ("VPN-Light"). In
order for this to work, you (macOS users) need to install [Microsoft Remote
Desktop for
Mac](https://www.techspot.com/downloads/4698-microsoft-remote-desktop-for-mac.html),
and after installation point your browser to

[https://vpn.nrm.se/home](https://vpn.nrm.se/home)

where you login using your NRM credentials. This will start a remote Windows
desktop running the NRM Windows version (Windows Server 2012).


### Connect to NRM Windows using a Remote Desktop in your Web browser

**UPDATE Wed 18 Mar 2020**

This seems to work on Linux as well, and without having to actively install
separate software (see **Note**)!

1. Point your web browser to
   [https://vpn.nrm.se/home](https://vpn.nrm.se/home),
2. Enter your `NRMUSERNAME` and `NRMPASSWORD`. Upon successful login, you have
   now entered the "SSL-VPN Portal".
3. Click on the "Remote Desktop" bookmark.
4. Enter your `NRMUSERNAME` and `NRMPASSWORD`


### Browse Shared Windows Folders (e.g., "X:" and "Y:") in your Web browser

With the new SSL-VPN Portal, you can now browse folders and download files from
the shared NRM-Windows partitions (e.g. **X:**, and **Y:**).  See [Shared
Windows Drives](Shared-Windows-Drives) for more information.


**Note:** Currently I do not know exactly which Linux programs that are
necessary for the connection to work. I tried it on two standard machines
(running Xubuntu 18.04), and with Chrome (v.80.0.3987.149), Chromium
(v.80.0.3987.87), and Firefox (v.74.0). Notes on the exact setup are still to
be provided.

In addition, NRM IT calls this solution "VPN-Light", but for what reason, I
don't know.  There might be some limitations compared to their "VPN-Solution".
Details on this are to be provided.

**Note 2:** To be able to work remotely (without the need of a VPN), there is
already a working [SSH solution](SSH).

**Detailed descriptions on a detailed setup, as well as on the presumed
limitations of "VPN-Light", are most welcome.**

