- Last modified: Tue Dec 04, 2018  03:00PM
- Sign: JN
- Tested on: Xubuntu 18.04
- Solved: **No**

NRM have a "cloud solution" for sharing files - [https://nrmowncloud.nrm.se/owncloud](https://nrmowncloud.nrm.se/owncloud).

You can easily login and work with the service using a web browser (tested using Chrome).
One limitation when using the web interface is the maximum file size allowed to upload.
This limit is set by the web server, and can *potentially be changed by NRM-IT*.

There is also a [ownCloud Client](https://doc.owncloud.org/desktop/2.1/#) for Linux.
This client should not pose any limits for file sizes.

I (JN) tried this client back in 2016(?) and could not get it to work as wanted.
I wanted to upload a file to ownCloud, and then delete it from my local hard drive.
The ownCloud Client, however, is set up by dedicating a local folder as your ownCloud folder,
and the files you want to share are then to be located there. What happened when you uploaded
a file, deleted it on local hd, closed the client, was that next time you started the client,
the software started to sync the local and remote ownCloud folders. Hence downloading the 
(potentially huge) file again to your local hd. I could not get it to work, and my questions to
NRM-IT have remained unanswered.

**Description on a working solution is most welcome.**
