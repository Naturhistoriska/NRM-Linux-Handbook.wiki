![Linux working](img/linux-working.png)

- Last modified: fre jun 18, 2021  02:18
- Sign: JN
- Tested on: Xubuntu 20.04
- Solved: Yes

There are two backup servers at NRM where users can store data for "a longer
term".  Exactly what "longer-term storage" means is probably not decided, but
if you need to plan ahead, it would be good to ask the head of research (FA) at
NRM for answers.

To gain access to these servers, you need to send an email to NRM-IT
(mailto:support@nrm.se) saying "I need access to the backup server".

Standard SSH access can be made using SSH-keys, and you need to provide your
public RSA-key to NRM-IT.  Direct access to the servers are, however, not
currently allowed unless you either use a NRM MS Windows computer with special
permissions, or if you access directly from `rackham.uppmax.uu.se`. Rumour has
it that you may also get drag-and-drop access from NRM MS Windows if behind the
NRM firewall -- if you ask for it. Again, ask NRM-IT for details.

The documentation below are details for transferring data files from
`rackham.uppmax.uu.se`.

## Transfer data from Uppmax to Backup at NRM - for Windows Dummies

First, a couple of things you want to learn:

- How to transfer files between computers using secure copy (`scp`)
- How to both view and edit files remotely on a UNIX/Linux system
- How to work with a queue system on, e.g.,
  [UPPMAX](https://uppmax.uu.se/support/user-guides/rackham-user-guide/)

### Notes

- Throughout, `nrmuser` is the username you have in the NRM Windows environment
  (Active Directory), and `uppmaxuser` is the user you have on a system on
  UPPMAX (e.g., on the login node `rackham.uppmax.uu.se`)
- The address to the backup server at NRM is `nrmdna01.nrm.se`.  Access is
  forbidden unless you connect from `rackham.uppmax.uu.se`, or from approved
  computers behind the NRM firewall.  Ask NRM-IT for help to set up an account
  (mailto:support@nrm.se).
- One piece of software that is useful for communicating with a UNIX/Linux
  computer from your NRM Windows computer is
  [MobaXterm](https://mobaxterm.mobatek.net/download.html).  A recommended
  alternative is to install Windows Subsystem for Linux
  ([WSL](https://docs.microsoft.com/en-us/windows/wsl/install-win10)), then you
  get (almost) a full Linux environment on your NRM Windows computer.  Ask
  NRM-IT for help (mailto:support@nrm.se).

### Procedure

Transfer files from `rackham.uppmax.uu.se` to `nrmdna01.nrm.se` is easiest done
using a command, `rsync`, which we will place inside a "transfer script".  The
transfer script is send from the login node `rackham.uppmax.uu.se`, to a queue
system (named SLURM) that is connected to a large number of compute nodes -
which will execute our `rsync` command.  Any process on that will last a while
will have to be debited to your account's designated monthly CPU hours.

The process involves some steps:

1. Find out what "project compute account number" you can use on rackham (e.g,
   "snic2021-1-234").  If unsure, type the command `groups` (in a terminal
   connected to `rackham.uppmax.uu.se`) and try one of those.

2. Find out where your sequences are located on rackham.uppmax.uu.se (full
   path, e.g., `/proj/snic2021-1-234/sequences/`)

3. Find out the name of your backup folder on `nrmdna01.nrm.se` (full path,
   e.g., `/projects/BIO-projects/nrmuser/`)

4. Edit "a transfer script", adding the information above. Edit locally on your
   NRM Windows computer in a text editor (not MS Word), save with UNIX/Linux
   line breaks - unless you know how to edit files on `rackham.uppmax.uu.se`.
   An example script can be found here:
   [`backup-to-nrm-slurm.txt`](backup-to-nrm-slurm.txt)

5. Transfer the "transfer script" to rackham from your MS Windows machine -
   either with "drag and drop" in MobaXterm or with secure copy (in a terminal
   in MobaXterm. Pay attention to all spaces and periods. The period in the end
   means "right here", and will place the file `backup-to-nrm-slurm.txt` in
   your home directory on `rackham.uppmax.uu.se`):

        scp /path/on/your/windows/to/backup-to-nrm-slurm.txt username@rackham.uppmax.uu.se:.

6. Login to `rackham.uppmax.uu.se`

        ssh uppmaxuser@rackham.uppmax.uu.se

7. To start the script ("by sending it to the queue in the slurm system"), you
   simply type

        sbatch /path/on/rackham/to/backup-to-nrm-slurm.txt

If you stand in your home directory (`cd $HOME`), and your script is there, you
simply type `sbatch backup-to-nrm-slurm.txt`.

The script will send your compute request to a queue, and after some time it
will locate a compute node and perform the task.  At this time you can close
down the connection to rackham and wait for an email.  You will receive an
email when the process is complete, or if something went wrong.  In the same
folder as where you typed "sbatch", there will be some output from the batch
system where possible errors are written.

8. After the transfer, login to `nrmdna01.nrm.se` and check if the files where
   transferred correctly (by "comparing the md5sums").

This can be done in many ways.  Personally I'm using a convenience script for
checking several files at once in a file hierarchy:
[https://github.com/nylander/Check_MD5SUMS](https://github.com/nylander/Check_MD5SUMS).
If you want to use it, and haven't configured your PATH on `nrmdna01.nrm.se`,
this is how you do it (one time only):

    - Login to `nrmdna01.nrm.se`

            ssh nrmuser@nrmdna01.nrm.se

    - Create your own `bin` folder

            mkdir -p $HOME/bin

    - Add your `bin` folder to the `PATH` (so any executable file therein can
      be found by the shell)

            cat << EOF >> $HOME/.profile
            if [ -d "${HOME}/bin" ] ; then
            PATH=${HOME}/bin:${PATH}
            export PATH
            fi
            EOF

            source $HOME/.profile

    - Create a folder where to put downloaded software. For example

            mkdir -p $HOME/src

    - Download (clone) the `Check_MD5SUMS` source

            cd $HOME/src
            git clone https://github.com/nylander/Check_MD5SUMS.git

    - Copy the script `check_md5sums.sh` to your `bin` folder, and make sure it
      is executable, and finally read the help text

            cp $HOME/src/Check_MD5SUMS/check_md5sums.sh $HOME/bin/.
            chmod +x $HOME/bin/check_md5sums.sh
            check_md5sums.sh -h

Now, we can use the script:

First, navigate to the place where you transfered your data. For example

    cd /projects/BIO-projects/nrmuser/sequences

And run the script

    check_md5sums.sh

The script will start at the top folder and locate all md5sum files, and
compare the numbers given in them by the numbers calculated locally.  If there
is a mismatch (you will be alerted), the transfer wasn't complete.
Try again!

