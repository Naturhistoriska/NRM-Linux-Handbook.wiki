![Linux](img/linux-working.png) ![macOS](img/macos-unknown.png) ![Help wanted](img/help-wanted.png)

- Last modified: 2025-12-15 13:46:56
- Sign: JN
- Tested on: Xubuntu 24.04.3
- Solved: **Yes**

## MS Outlook Calendars

Much of the NRM planning and activities (most notably: meeting invites) are
handled through MS Outlook Calendar. For users not having MS Outlook, this
poses a challenge.

For the e-mail client [Thunderbird](https://www.thunderbird.net), there are
plugins that are supposed to work with MS outlook calendar communications, but
I have not managed to have them authenticate my user on the NRM system (tested
[TbSync](https://github.com/jobisoft/TbSync/wiki/How-to-get-started).

Instead, I have used the [DavMail](https://davmail.sourceforge.net) server that
can be used for e-mails (see [E-mail](E-mail.md)).  All calendar-functionality
is, however, not yet fully tested as of writing (Dec 2025).

Provided that you have DavMail installed (see [E-mail](E-mail.md)) you can set
up your NRM-calendar with Thunderbird as follows (See also
<https://davmail.sourceforge.net/thunderbirdcalendarsetup.html>):

1. In the calendar view in Thunderbird, click the `New Calendar...` link in the
   lower-left corner.
2. Choose `On the Network`
3. Specify your `NRMUSERNAME` as Username
4. Specify `https://localhost:1080` as Location.
5. Click `Find Calendars`
6. Provide your `NRMPASSWORD` and `OK` (May see an error message? Seems to work
   despite this.)
7. Select `Kalender` and click on `Properties`
8. Use a suitable `Calendar Name`, `Color` and make sure your `Email` address
   is correct, then `OK`.
9. Click on `Subscribe`
10. Back in the Calendar view in Thunderbird, you may have to manually change
    then name from "Home" to something more suitable.

