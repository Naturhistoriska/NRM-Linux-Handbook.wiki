- Last modified: Tue Dec 04, 2018  03:23PM
- Sign: JN
- Tested on: Xubuntu 18.04
- Solved: Yes

If your project need long-term storage space for larger amounts of data (for example,
sequence data), NRM-IT offers storage space on a server, `nrmdna.nrm.se`.

In order to start using this service, you need to send an email to <support@nrm.se>
saying you need a user and storage space on `nrmdna.nrm.se`.

To access the server, you need to use this specific syntax for providing your
"AD-user" to the server:

    $ ssh "NRMUSERNAME@nrm.se"@nrmdna.nrm.se

Your (or your project's) data will be available under `/dnadata/projects/NRMUSERNAME`.

One way of transferring larger amounts of data to this server is to use "`rsync` 
over `ssh`". A convenience script for this task can be found here:
[https://github.com/Naturhistoriska/backup2nrm](https://github.com/Naturhistoriska/backup2nrm)

**Reminder:** The disk area on `nrmdna.nrm.se` is for primary, non-reproducible data
(such as fastq files), and not computed data (such as sam/bam/vcf) or any other 
data that could be re-generated from the primary data.

