![Linux](img/linux-working.png) ![macOS](img/macos-unknown.png) ![Help wanted](img/help-wanted.png)

- Last modified: fre mar 28, 2025  03:15
- Sign: JN
- Tested on: Xubuntu 22.04
- Solved: Yes

The software [Zoom](https://www.zoom.com/) can be used on NRM computers and NRM
have purchased licenses ("on-prem" users) from
[SUNET](https://www.sunet.se/services/samarbete/emote).

However, there is officially no support for Zoom (["För Zoom finns ingen
support på
museet"](https://vega.nrm.se/stod-i-arbetet/it-stod/digitala-moten-skype-och-zoom)).

To benefit from the elevated user plan, **you need to login using SSO, with the
"company domain" set to the string `nrm-se`**.

## Install Zoom for Linux

- [Download Zoom for Linux](https://zoom.us/download?os=linux)

## Start zoom and login using SSO

![Login using SSH onad "nrm-se"](img/zoom-login.png)

Note that in step 2 you do not enter any credentials but head straight for the SSO button.

First time you login you will most probably also authenticate yourself with the
NRM server (fs.nrm.se(?)) and also reply on an authentication e-mail send to
your NRM-email address.

**Note 28 mar 2025: the connection have so far only been tested
from inside of the NRM firewall.**
