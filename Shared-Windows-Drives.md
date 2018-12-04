- Version: Fri 19 Oct 2018 02:29:08 PM CEST
- Sign: JN
- Tested on: Xubuntu 18.10
- Solved: Yes

Windows partitions are available using the samba protocol on

[smb://nrmsmb01/nrm-files/NRM](smb://nrmsmb01/nrm-files/NRM),
using your `NRMUSERNAME`, and group `NRM`.

#### CLI access using `smbclient`

Install smbclient

    $ sudo apt install smbclient

List available resources on smb server

    $ smbclient -L \\\\nrmsmb01 -U NRMUSERNAME -W NRM -m smb2

Connect to a resource on the server

    $ smbclient \\\\nrmsmb01\\Users -U NRMUSERNAME -W NRM -m smb2
    $ smbclient \\\\nrmsmb01\\nrm-files\\NRM\\FA\\BIO -U NRMUSERNAME -W NRM -m smb2

**Note:**
To `cd` into a folder with a white space in the folder name, prepend the folder name with a quote (`"`).

#### Mount SMB over SSH

You may mount a smb volume on your local computer by using `cifs` (Common Internet File System utilities).
Note that you need root (`sudo`) permissions for the mounting syntax used.:

    $ sudo apt install cifs-utils

    $ test -e ~/smb || mkdir --mode 700 ~/smb
    $ sudo mount -t cifs //nrmsmb01/nrm-files/NRM ~/smb \
      -o username=NRMUSERNAME,domain=NRM,noexec,nodfs,noperm

    $ touch ~/smb/FA/BIO/BIO_Privat/apa
    $ rm ~/smb/FA/BIO/BIO_Privat/apa
    $ sudo umount ~/smb

