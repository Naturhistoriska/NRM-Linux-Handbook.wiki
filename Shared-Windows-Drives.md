![Linux](img/linux-working.png)

- Last modified: tor apr 30, 2020  01:00
- Sign: JN
- Tested on: Xubuntu 18.04
- Solved: Yes

Windows users at NRM have access to both private and shared partitions provided
by the server systems. The common partitions are labeled **X:** and **Y:**,
where the **X:** partition points at a file area that is common to all NRM
users. The **Y:** partition is a direct link to the users department folder,
which is one part of what you find on **X:**.

Shared Windows partitions are available for non-Windows users via the
[samba](https://en.wikipedia.org/wiki/Samba_(software)) protocol on
[smb://nrmsmb01/nrm-files/NRM](smb://nrmsmb01/nrm-files/NRM), using your
`NRMUSERNAME`, and group `NRM`. The file path `nrm-files/NRM` would be the
equivalent to **X:**.

The private partition on the Windows server is accessible on
[smb://nrmsmb01/Users/NRMUSERNAME](smb://nrmsmb01/Users/NRMUSERNAME).


**Update tor 30 Apr 2020:** Unfortunately, NRM-IT decided to prevent users
from using this functionality described  in the section below.

<del>
### File Access through NRM's SSL-VPN portal
</del>

<del>
The [NRM VPN-solution](VPN) allows direct access to the shared Windows
partitions using a web browser.
</del>
<del>
1. Point your browser to [https://vpn.nrm.se/home](https://vpn.nrm.se/home)
2. Supply your `NRMUSERNAME` and `NRMPASSWORD`
3. Click on "Quick Connection"
4. Click on "SMB/CIFS"
5. In the "Folder" field, enter the folder path you wish to access. For
   example, to access **X:**: `//nrmsmb01/nrm-files/NRM`.
6. Supply your username as such (with the leading domain name and
   backward-slash): `NRM\NRMUSERNAME`, and then your `NRMPASSWORD`.
</del>
<del>
You can browse folders by clicking on the links. Beware, however, that any file
you click on will be downloaded without prompting (tested using Chrome
v.80.0.3987.149). You can also use the graphical user interface to download
and upload files, create folders, and rename and delete files.
</del>


### CLI access using `smbclient`

Install smbclient

    $ sudo apt install smbclient

List available resources on smb server

    $ smbclient -L \\\\nrmsmb01 -U NRMUSERNAME -W NRM -m smb2

Connect to a resource on the server

    $ smbclient \\\\nrmsmb01\\Users -U NRMUSERNAME -W NRM -m smb2
    $ smbclient \\\\nrmsmb01\\nrm-files\\NRM\\FA\\BIO -U NRMUSERNAME -W NRM -m smb2

**Note:**
To `cd` into a folder with a white space in the folder name, prepend the folder
name with a quote (`"`).


### Mount SMB over SSH

You may mount a smb volume on your local computer by using `cifs` (Common
Internet File System utilities). Note that you need root (`sudo`) permissions
for the mounting syntax used. Note also that the examples given below will
only work from within the NRM-IT firewall.

    $ sudo apt install cifs-utils
    $ test -e ~/X || mkdir --mode 700 ~/X
    $ sudo mount -t cifs //nrmsmb01/nrm-files/NRM ~/X \
      -o username=NRMUSERNAME,domain=NRM,noexec,nodfs,noperm
    $ touch ~/X/FA/BIO/BIO_Privat/apa
    $ rm ~/X/FA/BIO/BIO_Privat/apa
    $ sudo umount ~/X

And, an example for accessing the BIO-department folder as "Y":

    $ test -e ~/Y || mkdir --mode 700 ~/Y
    $ sudo mount -t cifs //nrmsmb01/nrm-files/NRM/FA/BIO ~/Y \
      -o username=NRMUSERNAME,domain=NRM,noexec,nodfs,noperm
    $ touch ~/Y/BIO_Privat/apa
    $ rm ~/Y/BIO_Privat/apa
    $ sudo umount ~/Y

As an alternative of using the command line to mount/unmount, one may
put relevant entries in the `/etc/fstab` in order to do an automatic
mount at upstart. In addition, if you are comfortable with storing
your password in plain text, you may create a "credentials" file
in your home directory. Examples are given below:

Example credentials file (here called `~/.nrm-share`).
Make sure to replace `NRMUSERNAME` and `NRMPASSWORD`:

    username=NRMUSERNAME
    password=NRMPASSWORD
    domain=NRM

Example entries to add to your `/etc/fstab`:

    //nrmsmb01.nrm.se/nrm-files /home/UNIXUSERNAME/X cifs credentials=/home/UNIXUSERNAME/.nrm-share,iocharset=utf8,uid=NRMUSERNAME 0
    //nrmsmb01.nrm.se/Users/NRMUSERNAME /home/UNIXUSERNAME/NRM-Win cifs credentials=/home/UNIXUSERNAME/.nrm-share,iocharset=utf8,uid=NRMUSERNAME 0

