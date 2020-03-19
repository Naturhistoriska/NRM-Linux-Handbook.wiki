![Linux](img/linux-working.png)

- Last modified: Thu Mar 19, 2020  09:50AM
- Sign: JN
- Tested on: Xubuntu 18.04
- Solved: Yes 

NRM is using a system called [Primula]() to handle information about salary,
vacations, travel expenses etc. As an employee at NRM you reach the Primula
application from a web browser by first logging in to the [Vega
pages](https://vega.nrm.se) (using your `NRMUSERNAME` and `NRMPASSWORD`), and
then following the link "Primula webb".  This link will open a new tab or
window where you need to (make sure to select "Naturhistoriska riksmuseet", and
then) provide your login name as `NRMUSERNAME@nrm.se` (and use your
`NRMPASSWORD`).

The system is provided by [Statens servicecenter](https://www.statenssc.se/)
and all issues related to the system should be directed directly to the
provider <span id="a1">[[1]](#f1)</span>.


#### Access to Primula from outside NRM

One issue you may encounter is that the link on Vega to Primula,
[https://nrm.hr.evry.se/](https://nrm.hr.evry.se/), is not accessible from
outside the NRM's firewall. This can potentially be solved by using a [VPN
solution](VPN) (currently untested). One working solution is, however, to use
[SSH-tunneling](SSH), where you simply start a web browser on a computer inside
the NRM firewall, and forward the display to your local machine.


**Footnote**

1. <span id="f1"></span> Contact [Statens
   servicecenter](https://www.statenssc.se/) about Primula issues by creating
   an issue ("Skapa ärende") on their website "Portalen"
   ([https://portalen.statenssc.se](https://portalen.statenssc.se)). Use your
   `NRMUSERNAME@nrm.se` and `NRMPASSWORD` to login. The pages seems to be all
   in Swedish, by the way.

