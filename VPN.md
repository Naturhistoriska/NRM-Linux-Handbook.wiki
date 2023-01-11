![Linux](img/linux-working.png) ![macOS](img/macos-unknown.png) ![Help wanted](img/help-wanted.png)

- Last modified: ons jan 11, 2023  09:14
- Sign: JN
- Tested on: Xubuntu 22.04
- Solved: **In progress**

To access computers behind the NRM firewall from outside, the museum now (Nov
2022) offer VPN-access for Linux users. The requirement is that the software
FortiClient VPN (provided by NRM-IT) is used.  Furthermore, the following setup
needs to be performed at NRM.

## Create a certificate

### Step one

(Note: According to NRM-IT instructions, the openssl commands needs to be
performed as super user (`sudo`). Unclear why. If you experience problems
related to file permissions, try with `sudo openssl`.)

    $ openssl req -new -newkey rsa:4096 -nodes -keyout nrm.key -out nrm.csr

    Country Name (2 letter code) [AU]: SE
    State or Province Name (full name) [Some-State]: <Leave empty>
    Locality Name (eg, city) []: Stockholm
    Organization Name (eg, company) [Internet Widgits Pty Ltd]: NRM
    Organizational Unit Name (eg, section) []: <Dept. acronym>
    Common Name (e.g. server FQDN or YOUR name) []: <Your Name>
    Email Address []: <Your.Name@nrm.se>

    Please enter the following 'extra' attributes
    to be sent with your certificate request
    A challenge password []: <Leave empty>
    An optional company name []: <Leave empty>

### Step two

(Note: the NRM web page for generating certificates can only be reached from a computer 
behind the NRM firewall)

- Visit <https://nrmcert01.nrm.se/certsrv> (and proceed with your browser
  despite the security warnings).
- Login using your NRM credentials but add `NRM\` in front of your user name.
  For example: `NRM\foobar`.
- Choose "Request certificate"
- Choose to "submit an advanced certificate request"
- Open your file `nrm.csr` with a text editor and cut-and-paste all of the file
  content in to the empty field for a "Saved Request"
- For "Certificate Template", choose "User"
- Leave "Additional Attributes" empty
- Click "Submit"
- Choose "DER encoded"
- Download certificate
- Rename certificate to your `NRMUSERNAME` (keep suffix `.cer`)

### Step three

    $ openssl x509 -in NRMUSERNAME.cer -inform DER -out NRMUSERNAME.pem -outform PEM
    $ openssl pkcs12 -export -out NRMUSERNAME.p12 -inkey nrm.key -in NRMUSERNAME.pem

Specify an "Export password".

## Install FortiClient VPN Client

The version for NRM users is available from the NRM Windows Network (The tested
version is `forticlient_vpn_6.4.9.1083_amd64.deb`):

`smb://nrmsmb01/nrm-files/NRM/VA/ITS/ITS_Publik/Forticlient_VPN_Linux/`

(See [this
link](https://github.com/Naturhistoriska/NRM-Linux-Handbook/wiki/Shared-Windows-Drives)
on how to access shared files on the local NRM Windows network)

Alternatively, you may download the "VPN-only version of FortiClient" directly
from <https://www.fortinet.com/support/product-downloads>. (**Note: untested
tis 10 jan 2023 11:45:59**)

Install the software. E.g.

    $ sudo apt install ./forticlient_vpn_6.4.9.1083_amd64.deb

This will install forticlient in `/opt/` and place a link to an executable file
in `/usr/bin/forticlient`.

Start the software and create a new VPN connection:

- Remote Gateway: macvpn.nrm.se
- Client Certificate: NRMUSERNAME.p12
- Provide the Export password

