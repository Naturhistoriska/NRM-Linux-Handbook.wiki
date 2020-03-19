Welcome to the NRM Linux Handbook wiki pages.

These pages contain information on how to set up and manage a computer
running GNU/Linux OS at the NRM.


## Introduction and Background

The IT infrastructure on NRM is centered around [Microsoft Active
Directory](https://en.wikipedia.org/wiki/Active_Directory) (NRM AD), for
controlling computers and services that is part of the NRM MS Windows domain.
If you are using an alternative OS on your hardware (other than the version of
MS Windows provided by NRM-IT), then you are officially "not part of the NRM
IT-structure"
([ITinfrastruktur.pdf](https://vega.nrm.se/download/18.33fd0cc4153c1375884b3e17/1461846421165/ITinfrastruktur.pdf)),
and hence, cannot count on that all services provided by NRM-IT are available to
you. You can still use many/most of the functions provided by the NRM IT
infrastructure, but you may need to take certain actions.

The following pages are a collection of issues, with or without a working
solution, that are part of the working environment for a Linux user at NRM.

**Please feel to contribute and comment to keep these documents &ndash; as well
as Linux-users at NRM &ndash; alive!**


### First recommendation

When arriving to NRM, please send your [MAC address](IP-number) to
NRM-IT (<support@nrm.se>) and tell them that you have a Linux OS.
There is a possibility that NRM-IT will take special actions, such as
putting your user/computer(s) in a "Linux-domain/group" (or similar) in
order for things to work more smoothly.


## Notes

- Each topic has a "Solved"-label where, "Yes" means that there is a full
  working solution. For a "**No**" label, there still might be a hack or
  workaround that will make some parts work. In addition, a number of badges in
  the top of the document will indicate the current status:
    - ![](img/linux-working.png) - A working Linux solution available.
    - ![](img/linux-not-working.png) - No working Linux solution available.
    - ![](img/linux-hack-available.png) - No viable Linux solution, but a hack
      or work-around, available.
    - ![](img/linux-unknown.png) - Unknown or untested issue. For the majority
      of topics, there would also be a ![](img/macos-unknown.png), since
      information from testing on macOS is lacking.
    - ![](img/help-wanted.png) - Help wanted to supply a solution, or with
      documentation

- `NRMUSERNAME` is the user you have on the "NRM Active Directory (AD)", or
  "NRM Windows system". It is usually a combination of the first letters in
  your first and last name.
  
- `NRMPASSWORD` is the password associated with
  the `NRMUSERNAME`.

- `UNIXUSERNAME` is the user you have on your local, or remote, Linux computer.
  This may, or may not be the same as the `NRMUSERNAME`.

- `NRM-IT` is the IT department at NRM. Contact info: <support@nrm.se>

