![Linux](img/linux-working.png)

- Last modified: mån jun 17, 2024  01:06
- Sign: JN
- Tested on: Xubuntu 22.04
- Solved: Yes

NRM have a "cloud" solution for sharing files -
[https://nrmcloud.nrm.se/](https://nrmcloud.nrm.se/). This is a local instance
of [NextCloud](https://nextcloud.com/).

You can easily login and work with the service using a web browser (tested
using Chrome, Chromium, Firefox). One limitation when using the web interface
is the maximum file size allowed to upload.  This limit (unknown at the time of
writing) is set by the web server, and can *potentially be changed by NRM-IT*.

There is also a [NextCloud command line
client](https://docs.nextcloud.com/desktop/latest/advancedusage.html#nextcloud-command-line-client)
for Linux. This client should not pose any limits for file sizes.


## Install command line client (for file sync)

For Ubuntu Linux (tested 17 June 2024):

    $ sudo add-apt-repository ppa:nextcloud-devs/client
    $ sudo apt update
    $ sudo apt install -y nextcloud-client

(See <https://docs.nextcloud.com/desktop/latest/advancedusage.html#nextcloud-command-line-client>)


## Syncing between local and remote

One example of syncing files between a local folder (`$HOME/nrmcloud/`) and a
folder on the NRM cloud (`/tmp`).  Note that in this example, the cloud-folder
`tmp` is located directly under the root of the user's cloud-file area ("All
files" in the web browser).  Note also that files will be synced. That is,
after the command, the file content of the two folders should be identical
(both sending and downloading as required).

    $ nextcloudcmd \
          --user NRMUSER  \
          --password NRMPASSWORD  \
          --path /tmp \
          $HOME/nrmcloud
          https://nrmcloud.nrm.se

For more examples, see
<https://docs.nextcloud.com/desktop/latest/advancedusage.html#nextcloud-command-line-client>.

As a note, there are also other software that can communicate with nexcloud
files. One interesting (untested by JN) is
<https://lightaffaire.com/code/cloud/cloud-cli>


## Sharing files

Currently, I recommend using the web-interface for sharing files. See
instructions here: <https://nextcloud.com/blog/sharing-in-nextcloud/>.

For command-line sharing, `cloud-cli` (<https://lightaffaire.com/code/cloud/cloud-cli>) 
may be an option. Or perhaps `nec` (<https://github.com/gnojus/nec>), or 
`nc_py_api` (<https://github.com/cloud-py-api/nc_py_api>).

**Tips on other examples are welcome!**


## Download tip

If you managed to upload a file to your user space on nrmcloud.nrm.se, 
and managed to create a link for sharing, this is one method to easily
download the desired file to a computer:

Assume the file name is `shared.tgz`, and the public link provided by
NRM-OwnCLoud is `https://nrmcloud.nrm.se/s/HaPin095YZvDIIg`, then to
download, add the string `download` in the end to get direct access to the
file. You need, however, make sure you manually name the file to its' original
name:

    $ curl -o shared.tgz "https://nrmcloud.nrm.se/s/HaPin095YZvDIIg/download"
    $ wget -O shared.tgz "https://nrmcloud.nrm.se/s/HaPin095YZvDIIg/download"


## Mount your NrmCloud partition from command line

You may communicate with your NextCloud partition by means of
[WebDAV](https://en.wikipedia.org/wiki/WebDAV). This will give you read and
write access to your files, but for handling link sharing etc, I recommend the
using the web interface. Below is a description on what I did to access the
drive (requires `sudo` privileges).

### 1. Install davfs2

    $ sudo apt install davfs2

### 2. Add your user to group davfs2

    $ sudo usermod -a -G davfs2 "$USER"
    $ su - $USER # or log out, log in

### 3. Reconfigure davfs2 mount permissions (to allow mounting by all users)

    $ sudo dpkg-reconfigure davfs2
    # and select Yes

### 4. Create local mount point

    $ mkdir -p ~/Nrmcloud

### 5. Mount (see Notes below)

    $ sudo mount -t davfs -o noexec,rw,uid=$USER,gid=$USER \
        https://nrmcloud.nrm.se/remote.php/webdav/ \
        /home/$USER/Nrmcloud

### 6. Unmount

    $ sudo umount ~/Nrmcloud

### Notes

When mounting the way described above, you will be prompted for your `NRMUSERNAME`,
and your `NRMPASSWORD`. You may circumvent the need for manually having to type
this, as well as automatically mount the NextCloud partition, by editing your
`/etc/fstab` as well as saving your credentials in a `~/.davfs2/secrets` file.
More documentation can be found on
<https://docs.nextcloud.com/server/20/user_manual/en/files/access_webdav.html>.

