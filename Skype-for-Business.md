![Linux](img/linux-not-working.png) ![Help wanted](img/help-wanted.png)

- Last modified: Thu Mar 19, 2020  03:34PM
- Sign: JN
- Tested on: Xubuntu 18.04
- Solved: **No**

The NRM Windows installations comes with the conference-software [Skype for
Business](https://www.skype.com/sv/business). For that reason, employees at NRM
might get invitations to participate in conference calls made with this
application in mind. For example, a user might be send a link:
<https://meet.nrm.se/some.name/K8KHLM7Y>, where the invited person is assumed
to click to start the application.

Unfortunately, there is no version of Skype for Business for Linux (see e.g.,
discussion on [this
link](http://skype4businessinsider.com/skype-for-business/how-to-access-skype-for-business-and-teams-services-on-linux-computers/).

There are, however, some suggestions on how Linux users can participate in
conference calls made by Skype for Business.

**Untested Thu 19 Mar 2020 12:07:16 PM CET**

### Add Android extensions to the Chrome web browser

You can run Skype for business in every linux distro where Chrome or Firefox
browser has been installed.  Just install an "Android apk" extension to your
browser which enables you to run arbitrary Android's app in your browser.

For Chrome:

1. go to the extensions, find and install ARC Welder
   (<https://chrome.google.com/webstore/detail/arc-welder/emfinbmielocnlhgmfkkmkngdoccbadn>)
2. go to the extensions, find and install APK downloader
   (<https://chrome.google.com/webstore/detail/apk-downloader/fgljidimohbcmjdabiecfeikkmpbjegm?hl=en>)
3. open APK downloader in your browser, then find and download "skype for
   business" to your computer
4. in your ARC Welder extension open apk file you've just downloaded (skype for
   business)
5. now you can run it from ARC welder

Source: [http://skype4businessinsider.com/skype-for-business/how-to-access-skype-for-business-and-teams-services-on-linux-computers/](http://skype4businessinsider.com/skype-for-business/how-to-access-skype-for-business-and-teams-services-on-linux-computers/)


### Use the NRM Remote Desktop Client

**Untested Thu 19 Mar 2020 12:09:22 PM CET**

The idea was to open an RDP-connection using the [SSL-VPN portal](VPN), and then use
the Skype for Business application.
There seems, however, to be obstacles for allowin video- and audio recording to be transferred
from the server to the client side. This can possibly(?) be configured by NRM IT?


**Description on a working solution is most welcome.**
