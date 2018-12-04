- Last modified: Tue Dec 04, 2018  03:25PM
- Sign: JN
- Tested on: Xubuntu 18.10
- Solved: Yes

You should be able to connect to the SSID `NRM-Wlan-web2`.
This network is aimed for computers that are "not connected
to the domain" ("ej domänansluten"), that is, a non-NRM-Win
OS computer.

As an alternative, you can use the `Eduroam` network, but
then you will not gain access to some NRM services.

Use your favourite tool to configure your wireless connection.
Below are the specific Wi-Fi security settings as displayed by \*buntu's
GUI tool `nm-connection-editor`.

#### Wi-Fi Security tab:

- Security: WPA & WPA2 Enterprise
- Authentication: Protected EAP (PEAP)
- Anonymous identity:
- CA certificate: (None)
    - [x] No CA certificate is required
- PEAP version: Automatic
- Inner authentication: MSCHAPv2
- Username: NRMUSERNAME
- Password:

**Notes:**

On \*buntu, settings for the connection is stored in
`/etc/NetworkManager/system-connections/NRM-Wlan-web2`

Useful link: [https://help.ubuntu.com/stable/ubuntu-help/net-wireless-troubleshooting.html.en](https://help.ubuntu.com/stable/ubuntu-help/net-wireless-troubleshooting.html.en)

