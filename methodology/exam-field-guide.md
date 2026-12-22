# Exam field guide

The sheet I plan to keep open during the exam, if the [exam rules](../exam-facts.md#what-i-can-use-during-the-exam) allow notes. Not a script to paste: the eJPT lab is dynamic, so this is a decision tree. For each phase it says the first move, what to read in the output, and which file has the rest of the commands. Authorized exam lab only.

How to read it: do the **first action**, look at **what it tells you**, then follow **→** to the file with the follow-up commands. When stuck, jump to [When stuck](#when-stuck).

---

## 0. Before the clock matters

- Write the **scope** at the top of my notes: in-scope ranges/hosts, out-of-scope, time left.
- Connect to the lab, confirm I can reach the network (`ping`, or a quick `nmap -sn`).
- One notes file **per host**, one folder for the engagement. Answer questions in the exam portal as I go, not at the end.
- Start a loot/creds note: every credential with where it was found and what it opens.

## 1. Map the network — what is alive

- **First action:** ping sweep the in-scope range → `sudo nmap -sn <range> -oA disc`
- **Read:** the list of live IPs. Write every one down before touching any single host.
- **If ping looks empty:** do not trust it. Hosts may block ICMP → scan a few common ports with `-Pn`.
- **→** [cheatsheets/nmap.md](../cheatsheets/nmap.md) (host discovery), [notes/02](../notes/02-footprinting-scanning.md).

## 2. Per host — the loop I repeat on every machine

This is the core. Run it on each live host, in order. Do not skip ahead.

1. **All TCP ports, fast, open only**
   - First: `sudo nmap -p- --min-rate 1000 -T4 -Pn <ip> -oA allports`
   - Read: which ports are open. That list drives everything else.
2. **Versions + default scripts on those ports only**
   - `sudo nmap -sV -sC -p <open ports> -Pn <ip> -oA detail`
   - Read: service **and version** of each port. Write every version down — it is what you search next.
3. **Top UDP ports** (easy to forget)
   - `sudo nmap -sU --top-ports 50 -Pn <ip> -oA udp` → catches SNMP, DNS, TFTP.
4. **Enumerate every service** (section 3 below), service by service.
5. **Find a way in** (section 4). Foothold → **enumerate the host again as the new user** (section 5).

**→** full nmap options in [cheatsheets/nmap.md](../cheatsheets/nmap.md); the why in [notes/02](../notes/02-footprinting-scanning.md).

## 3. Per service — what to check first when you see a port

Go down your open-port list. For each, the first thing to look at, then the file with the commands.

| Port | First look | Where the commands are |
|---|---|---|
| 21 FTP | anonymous login; version | [enumeration.md](../cheatsheets/enumeration.md) |
| 22 SSH | version; auth methods (use once you have creds) | [notes/03](../notes/03-enumeration.md) |
| 25 SMTP | banner; user enumeration (VRFY/RCPT) | [enumeration.md](../cheatsheets/enumeration.md) |
| 53 DNS | zone transfer (AXFR); reverse lookups | [recon.md](../cheatsheets/recon.md) |
| 80/443 HTTP(S) | full web pass (section below) | [web.md](../cheatsheets/web.md) |
| 111 rpcbind | `rpcinfo`; points to NFS | [enumeration.md](../cheatsheets/enumeration.md) |
| 139/445 SMB | shares, null session, version, users | [enumeration.md](../cheatsheets/enumeration.md) |
| 161 SNMP (UDP) | community `public`; dumps host info | [enumeration.md](../cheatsheets/enumeration.md) |
| 2049 NFS | `showmount -e`; world-readable exports | [enumeration.md](../cheatsheets/enumeration.md) |
| 3306 MySQL / 1433 MSSQL / 5432 Postgres | version; default/weak creds (if allowed) | [enumeration.md](../cheatsheets/enumeration.md) |
| 3389 RDP | version; creds if found | [notes/06](../notes/06-system-host-based-attacks.md) |
| 5985/5986 WinRM | command exec with valid creds | [notes/06](../notes/06-system-host-based-attacks.md) |
| 6379 Redis / 5900 VNC | unauthenticated access is common | [ports.md](../cheatsheets/ports.md) |

**Rule:** unauthenticated/anonymous/null/default access first, on every service — fastest wins.

**Web port?** fingerprint (`whatweb`) → `nikto` → content discovery (`gobuster`/`ffuf`) → read `robots.txt`, source, errors → if CMS, enumerate it (`wpscan`). **→** [web.md](../cheatsheets/web.md).

## 4. Find the way in

- **Version → known issue:** `searchsploit <product> <version>`, cross-check the CVE/advisory. **Read the exploit before running it.** **→** [notes/04](../notes/04-vulnerability-assessment.md), [notes/08](../notes/08-exploitation.md).
- **Misconfiguration:** anonymous access, readable share/export, default creds — often faster than a CVE.
- **Metasploit path:** `search` the service/version → `info` → set options → `check` → run. **→** [cheatsheets/metasploit.md](../cheatsheets/metasploit.md), [notes/07](../notes/07-metasploit.md).
- **Shell:** default to a **reverse** shell; listener with `nc -lvnp` or `multi/handler` (payload must match). **→** [cheatsheets/shells-and-pivoting.md](../cheatsheets/shells-and-pivoting.md).

## 5. After a foothold — on every shell

1. **Upgrade the shell** first (PTY trick) → [shells-and-pivoting.md](../cheatsheets/shells-and-pivoting.md).
2. **Situational awareness:** `whoami`/`id`, OS + patch level, interfaces/routes, listening ports. **A second network interface means there is a pivot to do.**
3. **Local enumeration** (automate, then read): WinPEAS / LinPEAS.
4. **Privilege escalation** → [privilege-escalation.md](../cheatsheets/privilege-escalation.md): Linux = `sudo -l`, SUID (`find / -perm -4000`), cron, kernel. Windows = `whoami /priv`, token/UAC, kernel, services.
5. **Credentials:** dump hashes (Pass-the-Hash even without cracking), crack offline, read config files/history/keys. **Reused creds move you sideways.** **→** [password-attacks.md](../cheatsheets/password-attacks.md), [notes/09](../notes/09-post-exploitation.md).
6. **File transfer** both ways → [cheatsheets/file-transfer.md](../cheatsheets/file-transfer.md).
7. **Pivot:** route tools through the host (`autoroute`, `portfwd`, SOCKS + proxychains), then **start section 2 again** against the newly reachable subnet. **→** [shells-and-pivoting.md](../cheatsheets/shells-and-pivoting.md), [notes/09](../notes/09-post-exploitation.md).

## 6. As you answer

- The questions guide you: a question naming a port, a file, a service tells you where to look next. Read the next unanswered question when unsure what to do.
- Screenshot or copy the evidence for each answer as you get it (hostnames, versions, flags, creds).
- Record every credential and every host the moment you find it.

## When stuck

In order, before hunting for a cleverer exploit:

1. **Enumerate more.** The answer is almost always a service you skimmed. Back to section 2/3 on that host.
2. **Did I scan all 65535 TCP ports?** And the top UDP ports?
3. **Non-standard port** hiding a standard service? Trust `-sV`, not the port number.
4. **Anonymous/null/default** access tried on every service?
5. **Reused credentials** tried on the other hosts and services?
6. **A second interface** on a host I own — is there a subnet I have not pivoted into?
7. Re-read the question. It usually points at the thing I missed.

## Time management

- Time limit, number of questions and pass mark: [exam facts](../exam-facts.md#format-and-rules).
- Every domain counts, so do not pour all the time into one host — spread across the network, come back.
- Sleep. People answer more on day 2 than they expect. A clear head finds the port you missed.
- Keep notes clean enough that you can stop and resume without re-doing work.

---

Full process reasoning in [00-workflow.md](00-workflow.md). Mistakes I actually make in [mistakes-log.md](mistakes-log.md). Authorized labs and the exam only.
