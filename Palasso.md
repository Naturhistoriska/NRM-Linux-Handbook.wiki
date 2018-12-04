- Last modified: Tue Dec 04, 2018  03:04PM
- Sign: JN
- Tested on:
- Solved: **No**/Yes 

When doing time reporting using the [Palasso](https://www.cgi.se/cgi-ip-solutions/hr-system-and-integration/palasso)
system, you need to communicate with a java program from inside your web browser. This could be challenging, if the
software(s) are not well designed.

When accessing Palasso ([https://pal01.ds.palasso.com:7665/palasso/](https://pal01.ds.palasso.com:7665/palasso/)),
what happens is that the link is pointing to a Java web start file (`egenrapportering.jnlp`). The Palasso
web page will also tell you that "if Egenrapportering doesn't start automatically, you should choose 'Öppna' (open)
in the menu that is displayed at the bottom of the page".

If you are using Chrome on Linux, Chrome will not run this file by default (for security reasons, I'm sure),
but tell you that "This type of file can harm your computer. Do you want to keep egenrapportering.jnlp anyway?". 
In order to start Palasso, you need to answer "Keep", to download the file. You can then run the file by
clicking on the file name displayed in the bottom left corner (the "download history").

The `egenrapportering.jnlp` will try to check the local java version, and fail if it doesn't manage
to fulfill its' requirements. Note that the test might fail even when the correct version is installed
(hence, the test code is not doing a thorough test).

Currently, I am able to launch the file when I click on the name inside Chrome, but **not** when double
clicking on the file icon in a file browser, or when I try to run the file using
`javaws egenrapportering.jnlp` ("Warning - your JRE - 1.8.0_03-Ubuntu - does not match requested JRE - 9").
These failures might very well be due to local settings, but I have not put enough time into this
to pinpoint the problems. My `javaws` points to `icedtea-web 1.6.2 (1.6.2-3.1ubuntu3)`, and my 
java version is "openjdk version "10.0.2" 2018-07-17".

Interesting reading regarding Java Web Start can be found [on this link](https://www.oracle.com/technetwork/java/javase/9-deprecated-features-3745636.html):

"*Java Applet and WebStart functionality, including the Applet API, The Java plug-in, 
the Java Applet Viewer, JNLP and Java Web Start including the javaws tool are all deprecated
in JDK 9 and will be removed in a future release.*"

**Description on a working solution is most welcome.**


