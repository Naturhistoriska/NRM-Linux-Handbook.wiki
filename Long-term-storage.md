![Linux](img/linux-working.png)

- Last modified: tor okt 17, 2019  12:08
- Sign: JN
- Tested on: Xubuntu 18.04
- Solved: Yes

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
[[Shared-Windows-Drives]].  For example (given that you have `cifs` installed,
see [[Shared-Windows-Drives]]):

    $ test -e ~/NRMDNA || mkdir --mode 700 ~/NRMDNA
    $ sudo mount -t cifs //nrmdna/projects ~/NRMDNA \
        -o username=NRMUSERNAME,domain=NRM,noexec,nodfs,noperm
    $ ls ~/NRMDNA
    $ sudo umount ~/NRMDNA

One way of transferring larger amounts of data to the `nrmdna.nrm.se` server is
to use "`rsync` over `ssh`". A convenience script for this task can be found
here:
[https://github.com/Naturhistoriska/backup2nrm](https://github.com/Naturhistoriska/backup2nrm)

**Reminder:** The disk area on `nrmdna.nrm.se` is for primary, non-reproducible
data (such as fastq files), and not computed data (such as sam/bam/vcf) or any
other data that could be re-generated from the primary data. Common sense.

