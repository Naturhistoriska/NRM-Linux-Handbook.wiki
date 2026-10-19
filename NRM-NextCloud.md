![Linux](img/linux-working.png)

- Last modified: 2026-10-19 16:01:58
- Sign: JN
- Tested on: Ubuntu 24.04
- Solved: Yes

## Store and share files on the (NRM) cloud

NRM have a "cloud" solution for sharing files -
[https://nrmcloud.nrm.se/](https://nrmcloud.nrm.se/). This is a local instance
of [Nextcloud](https://nextcloud.com/).

You can easily login and work with the service using a web browser (tested
using Chrome, Chromium, Firefox). One limitation when using the web interface
is the maximum file size allowed to upload. This limit (see [Notes](#notes)
below) is set by the web server, and can potentially be changed by `NRM-IT`.

Nextcloud also provides a [Nextcloud command line
client](https://docs.nextcloud.com/desktop/latest/advancedusage.html#nextcloud-command-line-client)
for Linux. This client should not pose any limits for file sizes.

There are also a number of code libraries available for
programmatic access (see examples below).

## Rclone

> Rclone - "One tool to rule them all!"

This tool ([rclone](https://rclone.org/)) seems to be able to accomplish
(almost) everything that you want to do. At least for copying files back and
forth from a Nextcloud server.

### Install rclone

There is an extensive collection of install instructions
(<https://rclone.org/install/>), which are easy to follow.

### Configure rclone connection for nrmcloud.nrm.se

For configuration, I did this (tested Oct 2026, rclone v1.72.1 on ubuntu 24.04,
and rclone v1.74.1 on ubuntu 22.04).

1. Find your "WebDAV URL" by logging in to the web interface
   (<https://nrmcloud.nrm.se>), then click on the "Files settings" link in the
   lower left corner, then scroll down to the WebDAV section. There you see
   your personal URL to be used if utilizing the WebDAV protocol for access.
   The string may look something like this:
   `https://nrmcloud.nrm.se/remote.php/dav/files/44B0DAF4-D44D-4824-BBB4-C5D4B2CA4A44`,
   and points to your personal Nextcloud root folder.

2. Start the interactive configuration by running `rclone config`, and follow these prompts:
    - `New remote n/s/q> n       (make a new remote)`
    - `name> nrmcloud            (name)`
    - `Storage> 59               (or other number for choosing WebDAV)`
    - `url> https://nrmcloud.nrm.se/remote.php/dav/files/44B0DAF4-D44D-4824-BBB4-C5D4B2CA4A44`
    - `vendor> 2                 (Nextcloud)`
    - `user> NRMUSERNAME         (use your NRMUSERNAME)`
    - `password y/g/n> y`
    - `password: NRMPASSWORD     (use your NRMPASSWORD)`
    - `confirm password: NRMPASSWORD`
    - `bearer_token>             (leave blank)`
    - `advanced config y/n> n`
    - `Keep this "nrmcloud" remote? y/e/d> y`
    - `e/n/d/r/c/s/q> q          (quit config)`

The configuration file is typically stored in `$HOME/.config/rclone/rclone.conf`.

**Note**: One alternative to providing your (securely kept and by rclone
encrypted) password is to create an "App password". This is currently untested
by me (JN).

### Test rclone with the nrmcloud remote connection

List directories in top level

    $ rclone lsd nrmcloud: -v -v

List all files in your nrmcloud

    $ rclone ls nrmcloud:

List files in a specific directory

    $ rclone ls nrmcloud:NRM/NRM-templates
    $ rclone lsf nrmcloud:NRM/NRM-templates

Download ([copy](https://rclone.org/commands/rclone_copy/)) a file from
nrmcloud

    $ rclone copy nrmcloud:NRM/NRM-templates/Presentation2.pptx .

Upload ([copy](https://rclone.org/commands/rclone_copy/)) a file to nrmcloud

    $ rclone copy Presentation2.pptx nrmcloud:NRM/tmp/

[Copy](https://rclone.org/commands/rclone_copy/) the content of a local
directory `Bkp` to a directory called `backup` on nrmcloud. The `backup`
directory will be created if it's not already present.

    $ rclone copy Bkp nrmcloud:NRM/tmp/backup

See the output of `rclone copy --help` and `rclone --help` for much more.

## Install Nextcloud desktop and command line client

For Ubuntu Linux (tested 17 June 2024):

    $ sudo add-apt-repository ppa:nextcloud-devs/client
    $ sudo apt update
    $ sudo apt install -y nextcloud-client nextcloud-desktop

(See <https://docs.nextcloud.com/desktop/latest/advancedusage.html#nextcloud-command-line-client>)

## Syncing between local and remote using nextcloudcmd

One example of syncing files between a local folder (`$HOME/nrmcloud/`) and a
folder on the NRM cloud (`/tmp`).  Note that in this example, the cloud-folder
`tmp` is located directly under the root of the user's cloud-file area ("All
files" in the web browser).  Note also that files will be synced. That is,
after the command, the file content of the two folders should be identical
(both sending and downloading as required).

    $ nextcloudcmd \
          --user NRMUSERNMAE  \
          --password NRMPASSWORD  \
          --path /tmp \
          $HOME/nrmcloud
          https://nrmcloud.nrm.se

For more examples, see
<https://docs.nextcloud.com/desktop/latest/advancedusage.html#nextcloud-command-line-client>.

## Sharing files and folders

Currently, I recommend using the web-interface for sharing files. See
instructions here: <https://nextcloud.com/blog/sharing-in-nextcloud/>.

For command-line sharing, `cloud-cli`
(<https://lightaffaire.com/code/cloud/cloud-cli>) may be an option. Or perhaps
`nec` (<https://github.com/gnojus/nec>), or even `nc_py_api`
(<https://github.com/cloud-py-api/nc_py_api>).

### Generate public URL from command line using nec

This example requires "nextcloud-desktop" (`nextcloud`) and "nextcloud-client"
(`nextcloudcmd`) to be installed. I did that through the PPA (above). I also
installed nec by downloading a binary from their releases (following
instructions in <https://github.com/gnojus/nec>).

First, you need to designate a local and a remote folder that are going to be
synced.

Local:

    $ mkdir ~/nrmcloud

Remote:

    $ nextcloud

This will start a "desktop service". Find the Nextcloud icon and select
"Settings".  There you can add details on which folder on
<https://nrmcloud.nrm.se> you wish to sync with your local folder ("Add Folder
Sync Connection").

Then, assume that you have a folder on your remote Nextcloud server named
"synced". If you wish to share a file `foo.tgz` with a public read URL, copy
the file to `~/nrmcloud`, sync, and run nec!

    $ cp foo.tgz ~/nrmcloud

    $ nec share ~/nrmcloud/foo.tgz
    https://nrmcloud.nrm.se/s/HaPin095YZvDIIg

Note: if you keep the Nextcloud desktop service running, folders are synced
automatically if you add new files. If the service is not running, you can sync
manually from command line before running nec. For example

    $ nextcloudcmd --path synced ~/nrmcloud https://NRMUSERNAME@nrmcloud.nrm.se

### Create a "file drop" folder for others to access

You may create a folder where others can upload files given that they have
access to the shared link. For example:

1. Use the web interface to create a folder ("+ New" > "Create new" > "New
   folder")
2. Click on the "Show sharing options" icon to the right of the folder name
3. Click on the "+" next to "Create public link"
4. Change the "Share link" from "View only" to "File request"
5. Finally, click on the "Copy public link of "Share link" to clipboard" icon
   to get the link (e.g. `https://nrmcloud.nrm.se/s/9FLn5fkxdk9FdKw`)

User can then access the link using a web browser, or programmatically using (a
modified link, see [here](https://github.com/nextcloud/server/issues/57021)),
e.g.

    $ curl -T text.txt \
        --header "X-Requested-With: XMLHttpRequest" \
        "https://nrmcloud.nrm.se/public.php/dav/files/9FLn5fkxdk9FdKw/text.txt"

or ([python](assets/upload_to_nrmcloud.py)):

```python
#!/usr/bin/env python3

"""
Name:    upload_to_nrmcloud.py
Usage:   upload_to_nrmcloud.py -a authstring filename(s)
         authstring is given after sharing a folder manually
         on nrmcloud.nrm.se (example: '9FLn5fkxdk9FdKw')
Version: 2026-04-27
Sign:    Johan Nylander
"""

import argparse
import requests

URL='https://nrmcloud.nrm.se/public.php/dav/files'

headers = {'X-Requested-With': 'XMLHttpRequest'}

def main():
    """ main """
    parser = argparse.ArgumentParser(
        description="Script that uploads file to shared nextcloud folder."
    )
    parser.add_argument("-a", "--auth-string",
        required=True,
        help="The auth string given from sharing a folder. Example: '9FLn5fkxdk9FdKw'"
    )
    parser.add_argument("-u", "--url",
        required=False,
        default = URL,
        help="The base url. Example: https://nrmcloud.nrm.se/public.php/dav/files"
    )
    parser.add_argument('-v', '--version',
        action='version',
        version='%(prog)s v0.2',
        help="Show program's version number and exit."
    )
    parser.add_argument("files",
        nargs="+",
        help="One or more files to upload"
    )

    args = parser.parse_args()
    auth = args.auth_string

    if args.url:
        url = args.url
    else:
        url = URL

    for myfile in args.files:
        print(f"Trying to upload {myfile} to\n  {url}/{auth}")

        with open(myfile, 'rb') as f:
            data = f.read()

        r = requests.put(
            f'{url}/{auth}/{myfile}',
            headers=headers,
            data=data,
            auth=(auth, ''),
            )

        print(f'  response code {r.status_code} (201 means \"Created\")')

if __name__ == "__main__":
    main()

```

When someone writes to your file-drop folder, you will receive an email from
nrmcloud@nrm.se saying "Activity at NRM Cloud".

### Download files programmatically

Here is an example using the python library
[webdavclient3](https://pypi.org/project/webdavclient3/)

First: log in to the nrmcloud web page, click on the "Files settings" link in
the lower left corner, then scroll down to the WebDAV section. There you see
your personal URL to be used if utilizing the WebDAV protocol for access.  The
string may look something like this:
`https://nrmcloud.nrm.se/remote.php/dav/files/44B0DAF4-D44D-4824-BBB4-C5D4B2CA4A44`,
and points to your personal Nextcloud root folder.

The following code downloads all files in the remote folder `remote`, and
places them in the local folder `local`. You need to provide your
`NRMUSERNAME`, and then your `NRMPASSWORD` (interactively).

```python
import getpass
import time
from webdav3.client import Client
from webdav3.exceptions import WebDavException

NRM_USERNAME = "joebro"
NRM_WEBDAV_HOSTNAME = "https://nrmcloud.nrm.se/remote.php/dav/files/44B0DAF4-D44D-4824-BBB4-C5D4B2CA4A44"
REMOTE_FOLDER = "remote"  # Path relative to your Nextcloud root
LOCAL_FOLDER = "/home/joebro/path/to/local"

MAX_RETRIES = 3
RETRY_DELAY = 5  # seconds

nrm_password = getpass.getpass('Enter your NRM password: ')

options = {
    'webdav_hostname': NRM_WEBDAV_HOSTNAME,
    'webdav_login': NRM_USERNAME,
    'webdav_password': nrm_password,
    'verbose': True,
    'webdav_verify': False,
    'timeout': 60,
}

client = Client(options)

def my_callback(current=None, total=None):
    '''
    Callback message. Currently no args seems to
    be passed internally.
    Used a return 0 as a temp fix.
    '''
    if current is not None and total is not None:
        percent = (current / total) * 100 if total else 0
        print(f"Downloaded {current} of {total} bytes ({percent:.2f}%)")
    else:
        print("Transfer command completed (but Callback called without arguments)")
        return 0

def download_with_retries(remote_path, local_path, callback=None, max_retries=MAX_RETRIES):
    '''
    Try download with attempts
    '''
    for attempt in range(1, max_retries + 1):
        try:
            print(f"Starting download attempt {attempt}...")
            client.download_sync(remote_path=remote_path, local_path=local_path, callback=callback)
            print("Download completed successfully.")
            return
        except WebDavException as e:
            print(f"WebDav error on attempt {attempt}: {e}")
        except Exception as e:
            print(f"General error on attempt {attempt}: {e}")
        if attempt < max_retries:
            print(f"Retrying in {RETRY_DELAY} seconds...")
            time.sleep(RETRY_DELAY)
        else:
            print("Max retries reached. Download failed.")

# This will download the *content* in remote and place them in folder local
download_with_retries(REMOTE_FOLDER, LOCAL_FOLDER, callback=my_callback)

```

## Download tip

If you managed to upload a file to your user space on nrmcloud.nrm.se,
and managed to create a link for sharing, below is one method to easily
download the desired file to a computer.

Assume the file name is `shared.tgz`, and the public link provided by
NRM-Nextcloud is `https://nrmcloud.nrm.se/s/9FLn5fkxdk9FdKw`, then to download,
add the string `download` in the end to the URL to get direct access to the
file:

    $ curl -JLO "https://nrmcloud.nrm.se/s/9FLn5fkxdk9FdKw/download"
    $ wget --content-disposition "https://nrmcloud.nrm.se/s/9FLn5fkxdk9FdKw/download"

## Mount your NrmCloud partition from command line

You may communicate with your Nextcloud partition by means of
[WebDAV](https://en.wikipedia.org/wiki/WebDAV). This will give you read and
write access to your files, but for handling link sharing etc, I recommend the
using the web interface. Below is a description on what I did to access the
drive (requires `sudo` privileges).  See also `rclone mount` if using
[rclone](#rclone) for alternatives.

Install davfs2

    $ sudo apt install davfs2

Add your user to group davfs2

    $ sudo usermod -a -G davfs2 "$USER"
    $ su - $USER # or log out, log in

Reconfigure davfs2 mount permissions (to allow mounting by all users)

    $ sudo dpkg-reconfigure davfs2
    # and select Yes

Create local mount point

     $ mkdir -p ~/Nrmcloud

Mount (see Notes below)

    $ sudo mount -t davfs -o noexec,rw,uid=$USER,gid=$USER \
        https://nrmcloud.nrm.se/remote.php/webdav/ \
        /home/$USER/Nrmcloud

Unmount

    $ sudo umount ~/Nrmcloud

## Notes

- When mounting the way described above, you will be prompted for your
  `NRMUSERNAME`, and your `NRMPASSWORD`. You may circumvent the need for
  manually having to type this, as well as automatically mount the Nextcloud
  partition, by editing your `/etc/fstab` as well as saving your credentials in
  a `~/.davfs2/secrets` file.  More documentation can be found on
  <https://docs.nextcloud.com/server/20/user_manual/en/files/access_webdav.html>.
- If logged in to the nrmcloud web page, click on the "Files settings" link in
  the lower left corner, then scroll down to the WebDAV section. There you see
  your personal URL to be used if utilizing the WebDAV protocol for access.
- Current settings (PHP) for the web server (updated Sept 2025):

| Variable | Setting |
| --- | --- |
| `upload_max_filesize` | 16G |
| `post_max_size` | 16G |
| `memory_limit` | 2048M |
| `max_execution_time` | 3600 sec |
| `max_input_time` | 60 sec |
