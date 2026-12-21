# 03 - Enumeration

Port scanning tells you a service is there. Enumeration is getting that service to tell you something useful: versions, usernames, shares, configuration, anything readable without credentials. This is the skill the exam tests hardest, because most footholds start with something a service leaked.

Two ways to enumerate each service: dedicated tools plus nmap scripts, and Metasploit auxiliary modules. The commands live in [cheatsheets/enumeration.md](../cheatsheets/enumeration.md) (per service) and [cheatsheets/metasploit.md](../cheatsheets/metasploit.md); this is the per-service thinking.

## The mindset

For every open port, ask three questions:

1. What is this, exactly, and what version?
2. What can I read without logging in?
3. What accounts or paths does it reveal that I can use next?

Write down everything, versions included. Many services leak information before any login.

## FTP (21)

File transfer. The first check is **anonymous login** (`anonymous` / any password): a misconfigured server lets you in and sometimes exposes a web root or backups. Grab the banner for the version and run it through searchsploit. Nmap: `ftp-anon`, `ftp-syst`.

## SMB (139/445)

Windows file sharing (Samba on Linux). One of the richest services to enumerate:

- **Shares**: list them, then read the ones that allow it. World-readable shares are a classic finding.
- **Users and OS info**: version, domain, sometimes a user list.
- **Null session**: connecting with no credentials, where allowed, can list shares and users.

Tools: `smbclient`, `smbmap`, `enum4linux`, nmap `smb-*` scripts. Note the SMB version: old SMBv1 points at known vulnerabilities (see [04](04-vulnerability-assessment.md) and [06](06-system-host-based-attacks.md)).

## Web server (80/443)

The biggest attack surface, so it gets its own module ([10-web-http.md](10-web-http.md)). At the enumeration stage: fingerprint the server and technologies, read headers, find hidden directories and files, identify any CMS. Tools: `whatweb`, `nikto`, `gobuster`/`ffuf`.

## MySQL (3306)

Relational database, often holding the web app's data. Check the version, whether it allows remote connections, and default or weak credentials where the rules allow testing them. A readable database is often the whole game.

## SSH (22)

Secure remote access. You rarely break SSH itself; you enumerate the version and auth methods, and use it once you have credentials from somewhere else. Note whether password auth is enabled.

## SMTP (25/465/587)

Mail. Beyond the version, SMTP can leak valid usernames through the `VRFY` and `EXPN` verbs (and `RCPT TO`), where testing is in scope. A confirmed username list feeds later phases.

## Other services to recognise

From [cheatsheets/ports.md](../cheatsheets/ports.md): SNMP (161/UDP, community string `public` leaks huge host detail), NFS (2049, `showmount -e` for exports), LDAP (389, anonymous bind), Redis (6379, often unauthenticated), rpcbind (111). The "unauthenticated by default" services are the fastest wins.

## Nmap scripts vs Metasploit auxiliary

- **Nmap scripts** are quick and scriptable: `nmap --script <service>-* -p <port> <target>`.
- **Metasploit auxiliary modules** fit when you are already working in MSF, or want results stored in the workspace database for the rest of the engagement. They cover scanning, enumeration and (where authorized) brute-forcing the same services.

Both are fine. Use whichever keeps your notes tidy.

## Practice (TryHackMe)

- *Network Services* and *Network Services 2* (Jr Penetration Tester path): SMB, Telnet, FTP, NFS, SMTP, MySQL, one at a time.
- *Enumeration* room for the general method.

## Reminders

- Finish enumerating every service before going deep on one. The thing you skim is usually the way in.
- Anonymous / null / default access first, always.
- Keep the versions. They are what you search next.
