# 06 - System and Host-Based Attacks

Getting a foothold on a Windows or Linux host by exploiting a service, a known CVE or a misconfiguration, then raising privileges once inside. Authorized lab targets only (Metasploitable, retired TryHackMe/HTB boxes, VMs I own).

This is the heaviest exam domain. The commands live in the [enumeration](../cheatsheets/enumeration.md), [privilege-escalation](../cheatsheets/privilege-escalation.md), [password-attacks](../cheatsheets/password-attacks.md), [windows](../cheatsheets/windows.md) and [metasploit](../cheatsheets/metasploit.md) cheatsheets; this is the map of techniques.

## Windows: frequently exploited services

| Service | Port | Typical path |
|---|---|---|
| IIS + WebDAV | 80/443 | find WebDAV, get/brute credentials, upload an `.asp`/`.aspx` payload for code execution |
| SMB/CIFS | 445 | known SMB vulns (EternalBlue), or authenticated code execution with PsExec once you have creds/hashes |
| RDP | 3389 | credentials if found; BlueKeep on old unpatched boxes |
| WinRM | 5985/5986 | remote command execution with valid credentials (`evil-winrm`) |

- **WebDAV**: an HTTP extension that lets clients upload and manage files on a web server. If credentials are weak or guessable, upload a payload and execute it. Tools: `davtest`, `cadaver`.
- **SMB + PsExec**: with a valid username and password (or an NTLM hash), PsExec-style modules run code as that user. The bridge from "I have credentials" to "I have a shell".
- **EternalBlue (MS17-010)**: pre-auth RCE on SMBv1, Metasploit has check and exploit modules. See [04](04-vulnerability-assessment.md).

## Windows: privilege escalation

Once you have a low-privileged shell:

- **Kernel exploits**: the box is missing a patch; a matching exploit gives SYSTEM. Identify the version and patch level first.
- **UAC bypass** (e.g. UACMe): move from a filtered admin token to a full one.
- **Access token impersonation**: abuse `SeImpersonate`/`SeAssignPrimaryToken` privileges (the "Potato" family) to act as SYSTEM. Common on service accounts.
- **Alternate Data Streams (ADS)**: NTFS feature that hides data in a stream of a file; worth recognising for hiding payloads and for CTF-style tricks.

Enumerate first: `whoami /priv`, `systeminfo`, and a script like WinPEAS does the legwork.

## Windows: credentials and hashes

- **LM and NTLM**: how Windows stores password hashes. LM is ancient and weak; NTLM (NTHash) is what you will see. Stored in the SAM, and in memory (LSASS).
- **Dumping**: `mimikatz` reads hashes and sometimes plaintext from memory; `hashdump` (Meterpreter) reads the SAM.
- **Pass-the-Hash (PtH)**: authenticate with the NTLM hash itself, no cracking needed. Feed the hash to PsExec, `evil-winrm` or `crackmapexec` to move to other hosts that share the credential. This is why dumping hashes matters even when you cannot crack them.

## Linux: frequently exploited services

Apache (80/443), SSH (22), FTP (21), Samba (445). Same idea: version to CVE, or misconfiguration to access.

## Linux: privilege escalation

From a low-privileged shell:

- **Kernel exploits**: unpatched kernel, matching exploit, root. Check `uname -a` against known ones (e.g. DirtyCow on very old kernels).
- **Misconfigured cron jobs**: a root cron running a script you can write to equals root on the next tick.
- **SUID binaries**: files that run as their owner. A SUID binary owned by root that can spawn a shell or write files is a straight path up. `find / -perm -4000 2>/dev/null`, then cross-check with GTFOBins.
- **sudo misconfig**: `sudo -l` shows what you can run as root; many entries map to a GTFOBins escape.
- **Writable sensitive files**: `/etc/passwd` writable, exposed private keys, credentials in config files.

Enumerate first: `sudo -l`, SUID search, and LinPEAS / linux-smart-enumeration.

## Linux: credentials and hashes

- Password hashes live in `/etc/shadow` (readable only as root). The format names the algorithm (`$6$` = SHA-512).
- With `/etc/passwd` and `/etc/shadow`, `unshadow` combines them and `john` or `hashcat` cracks them offline.

## The through-line

Foothold, then escalate, then collect credentials to reach the next host. Every box is: enumerate, find one weakness, exploit it, enumerate again as the new user. When stuck on privesc, the answer is almost always "enumerate more", not "find a cleverer exploit".

## Practice (TryHackMe)

- *Blue*, *Ice*, *Blaster* (Windows, named CVEs and privesc).
- *Vulnversity*, *Kenobi*, *Basic Pentesting* (Linux, SUID/cron/SMB).
- *Windows PrivEsc* and *Linux PrivEsc* rooms for the escalation catalogue.

## Reminders

- Enumerate the host as thoroughly as you enumerated the network.
- Dump hashes even if you cannot crack them: Pass-the-Hash.
- `sudo -l`, SUID, kernel version, cron: the four Linux privesc checks, every time.
