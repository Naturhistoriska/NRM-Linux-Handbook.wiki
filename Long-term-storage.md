![Linux unknown](img/linux-unknown.png) ![help wanted](img/help-wanted.png)

- Last modified: Thu Mar 19, 2020  11:28AM
- Sign: JN
- Tested on: Xubuntu 18.04
- Solved: ?


**Note tor 14 nov 2019:**

A new server, `nrmdna01.nrm.se`, is now available for storage. However, until
we receive more information from NRM-IT, the information below should be
considered obsolete. What you still can do is to send an email to
<support@nrm.se> saying you *"need a user and storage space on
`nrmdna01.nrm.se`"*. Please share any information you receive on how to
use the server.


**Old info below:**

If your project need long-term storage space for larger amounts of data (for
example, sequence data), NRM-IT offers storage space on a server,
`nrmdna.nrm.se`.

In order to start using this service, you need to send an email to
<support@nrm.se> saying you *"need a user and storage space on
`nrmdna.nrm.se`"*.

To access the server, you need to use this specific syntax for providing your
"Active Directory user" to the server:

    $ ssh "NRMUSERNAME@nrm.se"@nrmdna.nrm.se

Your (or your project's) data will be available under
`/dnadata/projects/NRMUSERNAME`.

You may also mount the partition locally using the same procedure as given in
[[Shared-Windows-Drives]]. For example (given that you have `cifs` installed,
see [[Shared-Windows-Drives]]):

    $ test -e ~/NRMDNA || mkdir --mode 700 ~/NRMDNA
    $ sudo mount -t cifs //nrmdna/projects ~/NRMDNA \
        -o username=NRMUSERNAME,domain=NRM,noexec,nodfs,noperm
    $ ls ~/NRMDNA
    $ sudo umount ~/NRMDNA

The example above for mounting using cifs only works from inside the NRM-IT
firewall.  For remote work, one might try to mount the partition on nrmdna
using `sshfs`. Note that in the example below, we use an ssh-alias `nrmdna` to
`nrmdna.nrm.se` (see [[SSH]]), since the DNS-name `nrmdna.nrm.se` is not
visible outside the NRM-IT firewall.

    $ sudo apt install sshfs
    $ test -e ~/NRMDNA || mkdir --mode 700 ~/NRMDNA
    $ sshfs 'NRMUSERNAME@nrm.se'@nrmdna:/dnadata/projects/NRMUSERNAME ~/NRMDNA
    $ ls ~/NRMDNA
    $ fusermount -u ~/NRMDNA

One way of transferring larger amounts of data to the `nrmdna.nrm.se` server is
to use "`rsync` over `ssh`". A convenience script for this task can be found
here:
[https://github.com/Naturhistoriska/backup2nrm](https://github.com/Naturhistoriska/backup2nrm)

**Reminder:** The disk area on `nrmdna.nrm.se` is for primary, non-reproducible
data (such as fastq files), and not computed data (such as sam/bam/vcf) or any
other data that could be re-generated from the primary data. Common sense.

**Note to NRM-IT:** If traffic from [UPPMAX compute
resources](https://uppmax.uu.se/resources/) is to be allowed through the NRM
firewall, you need to allow connections from (as a minimum):

    89.44.250.82 rackham1.uppmax.uu.se
    89.44.250.83 rackham2.uppmax.uu.se
    89.44.250.84 rackham3.uppmax.uu.se
    89.44.250.85 rackham4.uppmax.uu.se
    89.44.250.86 rackham5.uppmax.uu.se
    89.44.250.115 nat1.uppmax.uu.se
    89.44.250.117 nat.uppmax.uu.se

