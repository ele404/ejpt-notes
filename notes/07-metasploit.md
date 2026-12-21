# 07 - The Metasploit Framework (MSF)

Metasploit is the framework that ties the whole engagement together: scanning, enumeration, exploitation, payloads, post-exploitation and pivoting, all with a shared database of what you have found. For the eJPT it is the single most useful tool to be fluent in. The command reference is [cheatsheets/metasploit.md](../cheatsheets/metasploit.md); this is how the pieces fit.

## What it is

A collection of modules you load, configure and run from `msfconsole`. The value is not any one exploit; it is that enumeration results, credentials and sessions all live in one place and feed each other.

## Module types

| Type | Does |
|---|---|
| `auxiliary` | scanning, enumeration, brute-force, fuzzing (no payload) |
| `exploit` | delivers a payload through a vulnerability |
| `payload` | the code that runs on the target (e.g. a reverse shell, Meterpreter) |
| `post` | runs after you have a session: local enum, hash dump, persistence |
| `encoder` / `nop` | reshape a payload (evasion, compatibility) |

## The database and workspaces

Start PostgreSQL and `msfdb init` once, then one `workspace` per lab. The database stores hosts, services, vulns, credentials and loot, so `db_nmap` or an imported `-oX` scan populates `hosts` and `services`, and `hosts -R` sets `RHOSTS` from what you found. This is what keeps notes straight across a multi-host engagement.

## A typical flow in MSF

1. `workspace -a labX`, then `db_nmap -sV <target>` (or import an nmap XML).
2. `services` to see what is open; `search` for matching auxiliary/exploit modules.
3. Auxiliary modules to enumerate and confirm (FTP, SMB, HTTP, MySQL, SSH, SMTP).
4. Vulnerability scanning: MSF modules, or import Nessus results, or WMAP for web apps.
5. Pick an exploit, set `RHOSTS`/`LHOST`/payload, run `check` where supported, then exploit.
6. Land a **Meterpreter** session and move to post-exploitation.

## Payloads with msfvenom

`msfvenom` generates standalone payloads (`.exe`, `.elf`, `.php`, scripts) for when you deliver code yourself rather than through an exploit module. You pick payload, `LHOST`, `LPORT` and format; encoders can reshape the bytes. Pair it with a matching `multi/handler` to catch the connection.

## Meterpreter

An in-memory payload with a rich command set: file transfer, `getuid`, `getsystem`, `hashdump`, screenshotting, process migration, port forwarding. Staged vs stageless matters for reliability and size; know that both exist.

## Post-exploitation in MSF

Post modules automate local enumeration, hash dumping (`hashdump`, Kiwi/Mimikatz), persistence, enabling RDP, keylogging and clearing logs. Covered as technique in [09-post-exploitation.md](09-post-exploitation.md).

## Pivoting

Once you own a host on two networks, MSF routes traffic through that session (`autoroute`, `portfwd`, SOCKS) so you can scan and exploit a second subnet you could not reach directly. The classic eJPT lab shape. See [shells-and-pivoting.md](../cheatsheets/shells-and-pivoting.md).

## Interfaces

`msfconsole` is the main one. `msfvenom` for payloads. Armitage is an optional GUI over the same framework; nice for visualising hosts, not required.

## Practice (TryHackMe)

- *Metasploit: Introduction* (free) and *Metasploit: Exploitation* / *Metasploit: Meterpreter*.
- Any boot2root: do the whole thing inside MSF once, workspace and all, to build the muscle memory.

## Reminders

- One workspace per target; let the database hold your findings.
- `search`, then `info`, then set options, then `check` before firing.
- Get Meterpreter, then think post-exploitation and pivoting.
