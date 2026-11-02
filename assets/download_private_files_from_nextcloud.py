#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyright © 2026 nylander <johan.nylander@nrm.se>
#
# Distributed under terms of the MIT license.

"""

"""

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

