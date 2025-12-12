![Linux](img/linux-working.png)

- Last modified: 2025-12-12 10:07:07
- Sign: JN
- Tested on: Xubuntu 18.04
- Solved: Yes

## Handling e-mails at NRM without MS Outlook

The e-mail system on NRM assumes that all personel are using MS Outlook (hence
using MS Exchange protocols to handle e-mail and calendars). Furthermore, the
IMAP protocol was (is?) forbidden by `NRM-IT` due to "security reasons".

It is still possible to use other e-mail clients, and IMAP, but some steps are
necessary to get going.

One alternative to configuring your local e-mail client is to always use
Webmail in a web browser.  The URL to the NRM webmail is
[https://mail.nrm.se/owa](https://mail.nrm.se/owa).  Note that you specifically
need to ask for the secure http protocol (`https://`) due to an incomplete
configuration of the web server at `NRM-IT`.

## Setup IMAP with Thunderbird

This is one viable solution which uses a local gateway server
([davmail](http://davmail.sourceforge.net/)) in order to remap the MS Exchange
ports to the ports used by IMAP. You can then connect with any e-mail client ---
indirectly via the gateway server --- to the NRM Exchange server.

Download and install:

- Debian Linux (Ubuntu):
    - Alt. 1. `sudo apt install davmail`
    - Alt. 2. Download debian package [`davmail_version-1_all.deb`](http://sourceforge.net/projects/davmail/files/)
      and follow instructions at [DavMail Setup on linux](http://davmail.sourceforge.net/linuxsetup.html)
- Other:
    - Download platform independent package [`davmail-version.zip`](http://sourceforge.net/projects/davmail/files/)
    - and follow instructions at [DavMail Setup on linux](http://davmail.sourceforge.net/linuxsetup.html)

### Configuration of davmail (in the davmail GUI)

Under `Settings...`, in the `Main` tab, these are the settings I (JN) use at the moment:

    - Exchange protocol: Auto
    - OWA (Exchange) URL: https://mail.nrm.se/owa
    - Local POP port: 1110
    - Local IMAP port: 1143
    - Local SMTP port: 1025
    - Caldav HTTP port: 1080
    - Local LDAP port: 1389

### Configuration of Thunderbird

- Incoming server:
    - Server Type: IMAP Mail Server
    - Server Name: localhost
    - Port: 1143
    - User Name: `NRMUSER`

- Outgoing Server (SMTP):
    - Server Name: localhost
    - Port: 1025
    - User Name: NRM\`NRMUSER`
