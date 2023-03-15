![Linux](img/linux-working.png) ![macOS](img/macos-unknown.png) ![Help wanted](img/help-wanted.png)

- Last modified: ons mar 15, 2023  04:04
- Sign: JN
- Tested on: Xubuntu 22.04
- Solved: Yes

To access computers behind the NRM firewall from outside, the museum now (Nov
2022) offer VPN-access for Linux users. The requirement is that the software
FortiClient VPN is used.  Furthermore, the following setup needs to be
performed at NRM (behind the NRM firewall).

## Create a certificate

Note: According to NRM-IT instructions, the openssl commands below needs to be
run as super user (`sudo`). Unclear why. If you experience problems related to
file permissions, try with `sudo openssl`.

### Step one

Run the command below and answer the interactive questions:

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

1. Visit <https://nrmcert01.nrm.se/certsrv> (and proceed with your browser
  despite the security warnings).
2. Login using your NRM credentials but add `NRM\` in front of your user name.
  For example: `NRM\foobar`.
3. Choose "Request certificate"
4. Choose to "submit an advanced certificate request"
5. Open your file `nrm.csr` with a text editor and cut-and-paste all of the file
  content in to the empty field for a "Saved Request"
6. For "Certificate Template", choose "User"
7. Leave "Additional Attributes" empty
8. Click "Submit"
9. Choose "DER encoded"
10. Download certificate
11. Rename certificate to your `NRMUSERNAME` (keep suffix `.cer`)

### Step three

Run the commands below and provide an "Export Password" when prompted. The
password will be used later when importing the generated p12-certificate in to
the VPN-client software.

    $ openssl x509 -in NRMUSERNAME.cer -inform DER -out NRMUSERNAME.pem -outform PEM
    $ openssl pkcs12 -export -out NRMUSERNAME.p12 -inkey nrm.key -in NRMUSERNAME.pem

## Install FortiClient VPN Client

The VPN client software FortiClient VPN ("The VPN-only version") needs to be
downloaded and installed. It can be done directly from the company site:
<https://www.fortinet.com/support/product-downloads>, or from a shared
Windows folder at NRM
(`nrmsmb01/nrm-files/NRM/VA/ITS/ITS_Publik/Forticlient_VPN_Linux/`. See [this
link](https://github.com/Naturhistoriska/NRM-Linux-Handbook/wiki/Shared-Windows-Drives)
on how to access shared files on the local NRM Windows network). Choose one of
the `.deb` or `.rpm` files, depending on your preferences. Note: tested
version was `forticlient_vpn_6.4.9.1083_amd64.deb`.

Install the software. E.g.

    $ sudo apt install ./forticlient_vpn_7.0.7.0246_amd64.deb

This will install forticlient in `/opt/` and place a link to an executable file
in `/usr/bin/forticlient`.

## Start the VPN client and setup the connection to NRM

Start the software (by typing `forticlient`) and create a new VPN connection
with the following settings:

- Connection Name: NRM
- Remote Gateway: macvpn.nrm.se
- Client Certificate:
    - Prompt
    - +Import Certificate
    - Path: file:///path/to/NRMUSERNAME.p12
    - Password: (Provide the Export Password)
- Authentication: Save login
- Username: (supply your NRMUSERNAME)
- Check the box Do not Warn Invalid Server Certificate
- Save

After creating the profile, choose NRM as VPN Name, then your NRMUSERNAME
should show up. Provide your NRMPASSWORD  and click Connect to login to NRM's
network.

## Notes on the FortiClient VPN GUI

- **Important**: after creating a VPN profile, the file NRMUSERNAME.p12 should
  not be moved! If you move it, you have to edit the VNP-connection and add the
  certificate again.
- If you have problems connecting, take a look at the log files: Using the
  FortiClient VPN GUI, click on the Settings symbol (gear), then Logging,
  Export logs.  Choose a destination, and save. The GUI will save three log
  files as one compressed archive (`fct_linux_logs.zip`)

## Notes on the installation

The forticlient installation also installs a daemon which will start after boot
up, and continue running in the background. If you only need the VPN-client on
occasions, having the daemon running may not be desired. If you want to stop
the daemon, run

    $ sudo systemctl stop forticlient-scheduler

To start again:

    $ sudo systemctl start forticlient-scheduler

To disable starting forticlient after reboot:

1. Comment out the command (edit and add an `#` in front of the line) in file
   `/opt/forticlient/start-fortitray-launcher.sh`
2. `sudo systemctl disable forticlient-scheduler`

After step 1 and 2 above, forticlient daemon will not start after reboot. To
start the VPN client however, you first need to start the daemon, then the
client:

    $ sudo systemctl start forticlient-scheduler
    $ forticlient

The start/stop functionality could be wrapped in a script.
See example here:
[FortiClientVPN](https://gist.github.com/nylander/d58a9d4e1678f6aeb6632040d1d0abb3).

