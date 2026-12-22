# Quick recall

One page to skim in the last days before the exam. Not a method (that is [methodology/exam-field-guide.md](methodology/exam-field-guide.md)), just the facts I do not want to blank on. Authorized labs and the exam only.

## The loop, in six words

Discover · scan · enumerate · exploit · post · pivot. When stuck: **enumerate more**.

## Scanning, do not forget

- All 65535 TCP ports on the first pass, not the top 1000.
- `-sV` to confirm the service: a standard service can sit on any port.
- Top UDP ports too (SNMP, DNS, TFTP).
- A silent host may just block ping: `-Pn`.

## First check per service

| Port | First thing |
|---|---|
| 21 FTP | anonymous login |
| 22 SSH | version; use with found creds |
| 25 SMTP | user enumeration (VRFY/RCPT) |
| 53 DNS | zone transfer (AXFR) |
| 80/443 | whatweb → nikto → gobuster → robots/source |
| 139/445 SMB | null session, shares, version, users |
| 161 SNMP | community `public` |
| 2049 NFS | `showmount -e` |
| 3306/1433/5432 | default/weak DB creds |
| 3389 RDP / 5985 WinRM | creds → session |

Always: anonymous / null / default access first.

## Named issues to recognise

- **EternalBlue (MS17-010)** — SMBv1 RCE, old Windows.
- **BlueKeep (CVE-2019-0708)** — RDP RCE, old Windows (can crash it).
- **Shellshock (CVE-2014-6271)** — Bash via CGI, Linux.

## Shell reflexes

- Default to a **reverse** shell; `nc -lvnp <port>` to listen.
- Payload and handler must match exactly.
- Upgrade the shell first: `python3 -c 'import pty; pty.spawn("/bin/bash")'` + `stty`.

## Privilege escalation, first checks

- **Linux:** `sudo -l`, SUID (`find / -perm -4000 2>/dev/null`), cron, kernel version. Cross-check GTFOBins.
- **Windows:** `whoami /priv` (SeImpersonate), `systeminfo` (patches), services, saved creds.

## Credentials

- Dump hashes even if you cannot crack them → **Pass-the-Hash**.
- `/etc/shadow` + `/etc/passwd` → `unshadow` → john/hashcat.
- **Reused credentials move you between hosts.** Try every one everywhere.

## Pivoting trigger

A **second network interface** on a host you own = there is an internal subnet to pivot into. Route tools through it, then run the whole method again.

## Exam logistics

- Time limit, questions, pass mark and allowed resources: [exam facts](exam-facts.md). Every domain counts: do not sink all the time into one host.
- Answer questions in the portal as you go; screenshot evidence per answer.
- Record every credential and host the moment you find it.
- Sleep. Day 2 answers come easier than day 1 fears.
