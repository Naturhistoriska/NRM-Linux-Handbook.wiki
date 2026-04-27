#! /usr/bin/env python3

"""
Name:    upload_to_nrmcloud.py
Usage:   upload_to_nrmcloud.py [options] -a authstring filename(s)
         authstring is given after sharing a folder manually
         on nrmcloud.nrm.se (example: '9FLn5fkxdk9FdKw')
Version: 2026-04-27
Sign:    Johan Nylander
"""

import argparse
import requests

URL='https://nrmcloud.nrm.se/public.php/dav/files'

headers = {'X-Requested-With': 'XMLHttpRequest'}

passwd = 'LczZtQ5v7x'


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
    parser.add_argument("-p", "--password",
        required=False,
        default = '',
        help="The password (if required)."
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
            auth=(auth, passwd),
            )

        print(f'  response code {r.status_code} (201 means \"Created\")')

if __name__ == "__main__":
    main()
