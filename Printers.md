![Linux](img/linux-working.png)  ![macOS](img/macos-unknown.png)

- Last modified: 2026-01-29 14:47:52
- Sign: JN
- Tested on: Xubuntu 24.04
- Solved: **Yes**

## Access printers at NRM

There are several alternative ways of adding printers to a Linux computer.
Most desktop managers will have GUI-software for adding printers which work
pretty well. Other alternatives is to use cups (via a web browser), or to use
command line (`lp*`, etc).

Computers that are connected to the NRM Active Directory (most notably
NRM-Windows computers) already have access to a central printer queue (look for
`\\nrmprint01\NRM-PRINT` if needed). As a user, you submit your print job, and
then visit any printer at NRM where you login using your key card to "release"
your job.

I (JN) have not managed to get this procedure to work on Linux (as of 2023).
On the other hand, you can access printers given that you know their IP number.

### Example: Adding a printer given an IP number

1. Start the GUI app for adding printers. I (JN) have the Gnome Print Manager
   App installed:

        $ system-config-printer

2. "Add" -> "Network Printer" -> "LPD/LPR Host or Printer"

3. Add the IP number as "Host", select "LPD/LPR queue 'lpd'" as "Connection",
   then click "Forward"

4. The config-app will then search for suitable drivers. I chose the
   "recommended" version that came up under "Select printer from database".
   Then click "Forward". In the second panel ("Choose Driver"), you may see a
   selected driver.  For me, the pre-selected one did only print in BW, so I
   tried again with another alternative.

5. Click "Forward", and give the printer a suitable name, and finally "Apply".

6. Print a test page and you are hopefully done!

**Notes:**

- Settings are stored (on [\*buntu](https://help.ubuntu.com/lts/serverguide/cups.html.en))
in `/etc/cups/printers.conf`. 
- Useful link: [https://wiki.ubuntu.com/DebuggingPrintingProblems](https://wiki.ubuntu.com/DebuggingPrintingProblems)
- Useful link: [https://www.cups.org/doc/network.html](https://www.cups.org/doc/network.html)

**Protip:** *If you managed to find the IP of the printer near you, please put
a note/sticker with the IP (and date) on the actual printer.*

### Some useful commands:

    $ /usr/lib/cups/backend/snmp | less -S
    $ avahi-browse -a | grep Printer
    $ lpinfo -v | grep -P '://'
    $ lpstat -s

## Links

- <https://www.cups.org/doc/network.html>
