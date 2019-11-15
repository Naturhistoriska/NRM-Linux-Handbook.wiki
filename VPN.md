![Linux](img/linux-unknown.png) ![Help wanted](img/help-wanted.png)

- Last modified: fre nov 15, 2019  12:31
- Sign: JN
- Tested on: Xubuntu
- Solved: **No**

According to the support pages on NRM-IT (access Fri 15 Nov 2019), *"There is
now a VPN-solution for NRM. To get access to this service, send and email to
support@nrm.se"*

Furthermore, the information says "NRM is using
[FortiClient](https://www.forticlient.com/downloads)".

Instructions on how to install the FortiClient VPN on Linux are available here:
[https://www.forticlient.com/repoinfo](https://www.forticlient.com/repoinfo).

Example (Ubuntu 18.04) (**untested fre 15 nov 2019**):

    wget -O - https://repo.fortinet.com/repo/ubuntu/DEB-GPG-KEY | sudo apt-key add -
    deb [arch=amd64] https://repo.fortinet.com/repo/ubuntu/ /bionic multiverse
    sudo apt-get update
    sudo apt install forticlient

For instructions on how to configure the NRM-VPN connection, please contact <support@nrm.se>.

**Note:** To be able to work remotely (without the need of a VPN), there is
already a working [SSH solution](SSH).

**Description on a working solution is most welcome.**
