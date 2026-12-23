# Ports and services quick reference

Common ports and what to do when you find them. Not exhaustive; the ones that come up most in labs.

| Port | Service | First thing to check |
|---|---|---|
| 21 | FTP | Anonymous login; version for known exploits |
| 22 | SSH | Version; auth methods; weak/known credentials where allowed |
| 23 | Telnet | Banner; clear-text, so often a quick win if you have creds |
| 25 / 587 | SMTP | Banner; VRFY/EXPN for user enumeration; open relay (rules permitting) |
| 53 | DNS | Zone transfer (AXFR); reverse lookups for more hosts |
| 80 / 443 | HTTP(S) | Full web pass: fingerprint, Nikto, content discovery, CMS |
| 110 / 143 | POP3 / IMAP | Banner; credentials if found elsewhere |
| 111 | rpcbind | `rpcinfo`; points to NFS and other RPC services |
| 135 / 139 / 445 | MSRPC / NetBIOS / SMB | Shares, null sessions, OS info, user enumeration, known SMB vulns |
| 161 | SNMP (UDP) | Community strings (`public`); huge amount of host info if readable |
| 389 / 636 | LDAP | Anonymous bind; directory structure, users |
| 1433 | MSSQL | Version; default/weak credentials where allowed |
| 2049 | NFS | `showmount -e`; world-readable exports are a classic finding |
| 3306 | MySQL | Version; remote access; default/weak credentials |
| 3389 | RDP | Version; encryption; credentials if found |
| 5432 | PostgreSQL | Auth method; `trust` config; default credentials |
| 5900 | VNC | Security type "None" (no auth) is critical |
| 6379 | Redis | Unauthenticated access is common and powerful |
| 8080 / 8443 / 8000 | HTTP alt | Same as 80/443; often admin panels and dev apps |

The commands per service are in [enumeration.md](enumeration.md); web ports in [web.md](web.md).

## Reminders

- Non-standard ports hide standard services. A full TCP scan plus `-sV` catches them; the port number is a hint, the version scan is the truth.
- UDP is easy to miss: SNMP, DNS and TFTP all live there.
- "Unauthenticated access" services (FTP anon, NFS, SNMP, Redis, VNC None) are the fastest wins and the first things to check. My [service-checks](https://github.com/ele404/pentest-scripts#service-checks) script automates these checks.
