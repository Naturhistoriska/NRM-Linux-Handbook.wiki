![Linux](img/linux-working.png) ![macOS](img/macos-unknown.png) ![Help wanted](img/help-wanted.png)

- Last modified: tis jan 10, 2023  10:34
- Sign: JN
- Tested on: Xubuntu 22.04
- Solved: **In progress**

To access computers behind the NRM firewall from outside, the museum now (Nov 2022)
offer VPN-access for Linux users. The requirement is that the user
uses as special version of the software FortiClient VPN provided by NRM-IT.
Furthermore, the following setup needs to be performed at NRM.

## Create a certificate

### Step one

(Note: According to NRM-IT instructions, the openssl commands needs to be performed as super user (`sudo`). Unclear why (TODO: test w.o.).)

    $ sudo openssl req -new -newkey rsa:4096 -nodes -keyout nrm.key -out nrm.csr

    Country Name (2 letter code) [AU]: SE
    State or Province Name (full name) [Some-State]: <Leave empty>
    Locality Name (eg, city) []: Stockholm
    Organization Name (eg, company) [Internet Widgits Pty Ltd]: NRM
    Organizational Unit Name (eg, section) []: <Dept. acronym>
    Common Name (e.g. server FQDN or YOUR name) []: <Your name>
    Email Address []: <förnamn.efternamn@nrm.se>

    Please enter the following 'extra' attributes
    to be sent with your certificate request
    A challenge password []: <Leave empty>
    An optional company name []: <Leave empty>

### Step two

(Note: the NRM web page for generating certificates can only be reached from a computer 
behind the NRM firewall)

- Visit <https://nrmcert01.nrm.se/certsrv> (and proceed with your browser despite the security warnings).
- Login using your NRM credentials but add `NRM\` in front of your user name. For example: `NRM\foobar`.
- Choose "Request certificate"
- Choose to "submit an advanced certificate request"
- Open your file `nrm.csr` with a text editor and cut-and-paste all of the file content in to the empty field for a "Saved Request"
- For "Certificate Template", choose "User"
- Leave "Additional Attributes" empty
- Click "Submit"
- Choose "DER encoded"
- Download certificate
- Rename certificate to your NRM-username (keep suffix `.cer`)

### Step three

    $ sudo openssl x509 -in <username>.cer -inform DER -out <username>.pem -outform PEM
    $ sudo openssl pkcs12 -export -out <username>.p12 -inkey nrm.key -in <username>.pem

Specify an "Export password".

## Install FortiClient VPN Client

(Note: can only be done on a computer inside the NRM firewall)

The special version for NRM users is available as a `.deb` file from the NRM Windows Network:

`Y:\ITS_Publik\Forticlient VPN Linux forticlient_vpn_6.4.9.1083_amd64.deb`

(See [this link](https://github.com/Naturhistoriska/NRM-Linux-Handbook/wiki/Shared-Windows-Drives) 
on how to access shared files on the local NRM Windows network)

Install the software and create a VPN connection:

- Remote Gateway: macvpn.nrm.se
- Client Certificate: <username>.p12
- Provide the Export password

