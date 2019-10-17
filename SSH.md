![Linux](img/linux-working.png)

- Last modified: tor okt 17, 2019  12:16
- Sign: JN
- Tested on: Xubuntu 18.04
- Solved: Yes 

#### Background

We wish to access computers at NRM from the outside world.  Normally, access
between computers are made using the secure shell protocol (SSH).
Traditionally, access with the secure shell to NRM computers have been
forbidden by the NRM IT department. In 2015, however, there was a break
through: one server was set up which accepted incoming SSH traffic!  This
server (`nrmsshgateway.nrm.se`, alias `cc.nrm.se`) can then be used as a proxy
for reaching the computers you need behind the NRM firewall.

#### Setup

           +-----(INTERNET)-----+
           |                    |
    (local network)      (NRM network, .nrm.se)
           |                    |
           |               [cc.nrm.se]
           |                    |
           |              +-+-+-+-+-+
           |              | | | | | |
         [dell]           | | | | | +--- [dina-db]
                          | | | | +----- [nylander-desk]
                          | | | +------- [nylander-xps]
                          | | +--------- [msl1]
                          | +----------- [nrmdna]
                          +------------- [galaxy]
                                            |
                                            +--- [nrmsmb01]

I will assume that I'm logged in on my local computer (`dell`), and that I have
internet access and SSH-access (typically port 22).

The names `dina-db`, `galaxy` etc, are host names of computers we wish to
access. In addition, we might want to access other services, such as
`nrmsmb01`, which is the name of the computer hosting shared Microsoft Windows
files. 

The crucial link is to have access to `cc.nrm.se`, the computer at NRM allowing
access with SSH.

#### You need an Account on `cc.nrm.se`

1. To access `cc.nrm.se` you need to send your `id_rsa.pub` to the
   IT-department and tell them to set up an account. A good tip is to tell them
   that you wish a specific user name for the machine, which will ease the
   communication between computers.

2. Furthermore, you also have to provide the host names, and IP numbers of the
   machines you need to access at NRM!

The IT-department will add them manually to `/etc/hosts` on `cc.nrm.se`, like
this:

    IPNUMBEROFCOMPUTER COMPUTERNMAME.nrm.se ALIAS

**Notes:**

- An alternative solution would have been to set up two DNS-services, one for
  outside calls, and one from inside calls (more info
  [here](http://www.zytrax.com/books/dns/ch6/)), and then make sure the host
  names were correctly specified in the NRM DNS-servers.  Now, if your IP
  changes for your computer, you need to tell IT to manually change it on
  `cc.nrm.se`.
 
- Furthermore, your DNS resolution will not necessarily work if you, for
  example, switch from wired ethernet cable to wifi! (JN: solved?)

#### SSH to a computer behind the NRM firewall, through `cc.nrm.se`

Straight to the point, after getting an account and your destination computer
specified in `cc.nrm.se:/etc/hosts`, this will work:

    [dell]$ ssh -o ProxyCommand="ssh -W %h:%p cc.nrm.se" galaxy.nrm.se

Or, if you have OpenSSH &gt;v.7.3:

    [dell]$ ssh -J cc.nrm.se:22 galaxy.nrm.se

That's it! Now you are ready to work!

#### Save some typing, define Hosts in `~/.ssh/config`

1. Set up passwordless connections between `cc.nrm.se` and Hosts (`*.nrm.se`)

2. Add this to your `~/.ssh/config` (on dell)

        # cc.nrm.se
        Host nrmcc
            Hostname cc.nrm.se
            User UNIXUSERNAME-ON-CC.NRM.SE

        # galaxy.nrm.se via cc.nrm.se
        Host galaxy
            Hostname galaxy.nrm.se
            ProxyCommand ssh -W %h:%p nrmcc
            ServerAliveInterval 30

        # nylander-desk.nrm via galaxy.nrm.se via cc.nrm.se
        Host nylander-desk-galaxy
            Hostname nylander-desk.nrm.se
            ProxyCommand ssh -W %h:%p galaxy
            ServerAliveInterval 30

#### Now we can do:

    [dell]$ ssh galaxy
    [dell]$ scp file galaxy:.
    [dell]$ ssh -X galaxy firefox
    [dell]$ rsync -av -e ssh ~/tmp/ galaxy:~/tmp
    [dell]$ rsync -av -e ssh galaxy:~/tmp/ ~/tmp


