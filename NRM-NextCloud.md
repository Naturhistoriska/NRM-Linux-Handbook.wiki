![Linux](img/linux-working.png)

- Last modified: Thu Mar 19, 2020  09:48AM
- Sign: JN
- Tested on: Xubuntu 18.04
- Solved: Yes

NRM have a "cloud" solution for sharing files -
[https://owncloud.nrm.se/](https://owncloud.nrm.se/).

You can easily login and work with the service using a web browser (tested
using Chrome, Chromium, Firefox). One limitation when using the web interface
is the maximum file size allowed to upload.  This limit (unknown at the time of
writing) is set by the web server, and can *potentially be changed by NRM-IT*.

There is also an [ownCloud Client](https://doc.owncloud.org/desktop/) for
Linux.  This client should not pose any limits for file sizes.

I (JN) tried earlier versions of this client back in 2016(?) but could not get
it to work as wanted. The current version (as of March 2019) is untested by me
(JN).

## Download tip

If you managed to upload a file to your user space on owncloud.nrm.se, 
and managed to create a link for sharing, this is one method to easily
download the desired file to a computer:

Assume the file name is `shared.tgz`, and the public link provided by
NRM-OwnCLoud is `https://owncloud.nrm.se/index.php/s/HaPin095YZvDIIg`, then to
download, add the string `download` in the end to get direct access to the
file. You need, however, make sure you manually name the file to its' original
name:

    curl -o shared.tgz "https://owncloud.nrm.se/index.php/s/HaPin095YZvDIIg/download"
    wget -O shared.tgz "https://owncloud.nrm.se/index.php/s/HaPin095YZvDIIg/download"


## Mount your OwnCloud partition from command line

You may communicate with your Owncloud partition by means of WebDav. This will
give you read and write access to your files, but for handling link sharing
etc, I recommend the using the web interface. Below is a description on what I
did to access the drive (requires `sudo` privileges).

#### 1. Install davfs2

    $ sudo apt install davfs2

#### 2. Add your user to group davfs2

    $ sudo usermod -a -G davfs2 "$USER"
    $ su - $USER # or log out, log in

#### 3. Reconfigure davfs2 mount permissions
    
    $ sudo dpkg-reconfigure davfs2
    # and select Yes

#### 4. Create local mount point

    $ mkdir -p ~/Owncloud

#### 5. Mount (see Notes below)

    $ sudo mount -t davfs -o noexec,rw,uid=$USER,gid=$USER \
        https://owncloud.nrm.se/remote.php/webdav/ \
        /home/$USER/Owncloud

#### 6. Unmount

    $ sudo umount /home/$USER/Owncloud

### Notes

When mounting the way described above, you will be prompted for your `NRMUSERNAME`,
and your `NRMPASSWORD`. You may circumvent the need for manually having to type
this, as well as automatically mount the Owncloud partition, by editing your
`/etc/fstab` as well as saving your credentials in a `~/.davfs2/secrets` file.
More documentation can be found on
[https://doc.owncloud.com/server/user_manual/index.html](https://doc.owncloud.com/server/user_manual/index.html),
and on, e.g.,
[https://wiki.powerfolder.com/display/PF/Mount+WebDav+on+Linux](https://wiki.powerfolder.com/display/PF/Mount+WebDav+on+Linux).
