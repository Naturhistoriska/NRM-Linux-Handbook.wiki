#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyright © 2026 nylander <johan.nylander@nrm.se>
#
# Distributed under terms of the MIT license.

"""
Download files recursively from public nextcloud URL.
"""

import argparse
import getpass
import shutil
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import xml.etree.ElementTree as ET

import requests

DAV = {"d": "DAV:"}
PROPFIND = """\
<d:propfind xmlns:d="DAV:">
  <d:prop><d:resourcetype/></d:prop>
</d:propfind>
"""


def download_folder(session, url, destination):
    destination.mkdir(parents=True, exist_ok=True)

    response = session.request(
        "PROPFIND",
        url,
        headers={"Depth": "1", "Content-Type": "application/xml"},
        data=PROPFIND,
        timeout=(30, 120),
    )
    response.raise_for_status()

    if response.status_code != 207:
        raise RuntimeError("Server did not return a WebDAV directory listing")

    base = urlsplit(url)
    parent = unquote(base.path).rstrip("/") + "/"

    for entry in ET.fromstring(response.content).findall("d:response", DAV):
        href = entry.findtext("d:href", namespaces=DAV)
        if not href:
            raise RuntimeError("Directory entry has no WebDAV href")

        child_url = urljoin(url, href)
        child = urlsplit(child_url)
        remote_path = unquote(child.path).rstrip("/")

        if remote_path == parent.rstrip("/"):
            continue

        if (
            (child.scheme, child.netloc) != (base.scheme, base.netloc)
            or not remote_path.startswith(parent)
        ):
            raise RuntimeError(f"Unexpected directory entry: {href}")

        name = remote_path[len(parent):]
        if not name or name in (".", "..") or any(
            c in name for c in ("/", "\\", "\0")
        ):
            raise RuntimeError(f"Unsafe filename: {name!r}")

        target = destination / name
        if target.is_symlink():
            raise RuntimeError(f"Refusing to overwrite symlink: {target}")

        if entry.find(".//d:resourcetype/d:collection", DAV) is not None:
            download_folder(session, child_url.rstrip("/") + "/", target)
        else:
            print(target)
            with session.get(
                child_url, stream=True, timeout=(30, 120)
            ) as file_response:
                file_response.raise_for_status()
                with target.open("xb") as output:
                    try:
                        file_response.raw.decode_content = True
                        shutil.copyfileobj(file_response.raw, output)
                    except BaseException:
                        output.close()
                        target.unlink()
                        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("share_url")
    parser.add_argument("destination", type=Path)
    parser.add_argument(
        "--password", action="store_true", help="Prompt for the share password"
    )
    args = parser.parse_args()

    share = urlsplit(args.share_url)
    prefix, marker, token = share.path.rstrip("/").rpartition("/s/")
    if share.scheme != "https" or not share.netloc or not marker or "/" in token:
        parser.error("Expected an HTTPS public-share URL ending in /s/TOKEN")

    endpoint = (
        f"{share.scheme}://{share.netloc}"
        f"{prefix}/public.php/dav/files/{token}/"
    )
    password = getpass.getpass("Share password: ") if args.password else ""

    with requests.Session() as session:
        session.headers["X-Requested-With"] = "XMLHttpRequest"
        if args.password:
            session.auth = ("anonymous", password)
        download_folder(session, endpoint, args.destination)


if __name__ == "__main__":
    main()
