![Linux](img/linux-hack-available.png) ![Help wanted](img/help-wanted.png)

- Last modified: 2026-08-24 12:08:22
- Sign: JN
- Tested on: Xubuntu 24.04
- Solved: **No**

## Provide and change passwords at NRM

As a user on the NRM Windows domain, your `NRMUSERNAME` is associated with a
password. `NRM-IT` have rules and recommendations on how passwords should be
handled and designed (IT-säkerhet och
lösenord](https://vega.nrm.se/stod-i-arbetet/it-stod/it-sakerhet-och-losenord)).

Notably (rules enforced since summer 2026):

The IT accounts that you as a user receive to perform work at the museum are
personal and should never be shared with others.  It is your responsibility as
a user to have a password that is so advanced that it cannot be guessed.

The password is valid for 6 months (if 14 chars, otherwise longer(?)) and the
last 3 cannot be reused.

The password must contain at least 14 characters.
Three of the four different categories below must be used:

1. UPPER CASE
2. lower case
3. 0123456789
4. !@#%(/)?= (special characters)

Here is an inuitive explanation on the logic behind the length-requirement:
([https://xkcd.com/936/](https://xkcd.com/936/)).

## Expiration notice

A build-in feature of the setup of NRM AD is that members of the domain (i.e.,
MS Windows users) will receive a notice when they log in saying something in
the lines of "Your password is soon to expire, please change.". This message
does not reach Linux users working at NRM. The result is that one day, you can
suddenly not log in, not check your e-mail, etc. Previously, a Linux user had
then to find a MS Windows computer that was inside the NRM firewall, and then
change the password (when logging in).

Luckily, there is now an easy way, for all, not only Linux users, to change the
password: Use NRM web mail! There is even a warning notice displayed when it's
time to change (displayed when you try to login).

So, every now and then, especially near the X days limit, make sure to login to
[https://mail.nrm.se/owa](https://mail.nrm.se/owa) and change your password
there. Remember that if you are logging in to the webmail from outside the NRM
firewall, you have to use VPN (with 2 factor authentication)

## Procedure for changing your Windows AD password:

1. Visit [https://mail.nrm.se/owa](https://mail.nrm.se/owa)
2. Click on the gearwheel image in the upper right-hand corner
3. Select "Options"
4. In the left panel, select "General" -> "My Account"
5. Close to the bottom of the second column, there is a link "Change your
   password"
6. Change it (and remember the `NRM-IT` rules!)

