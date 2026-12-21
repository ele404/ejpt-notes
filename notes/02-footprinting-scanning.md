# 02 - Footprinting and Scanning

Finding live hosts, their open ports, the services behind those ports and, where possible, the operating system. This is the phase the exam rewards most: miss an open port and you miss everything behind it.

Nmap is the tool. Every command here is in [cheatsheets/nmap.md](../cheatsheets/nmap.md); this file is the why and the order.

## A little networking, because it changes how you scan

- **TCP** is connection-oriented: the three-way handshake (SYN, SYN-ACK, ACK) sets up a reliable, ordered channel. Most services you will attack (HTTP, SSH, SMB, FTP) are TCP.
- **UDP** is connectionless: no handshake, no delivery guarantee. Faster, and used by DNS, SNMP, TFTP, DHCP. It is easy to forget and often where a finding hides.
- **Ports**: 0-1023 well-known, 1024-49151 registered, the rest dynamic. A service can run on any port, so the port number is a hint and the version scan is the truth.

## Host discovery

The question is: which IPs in the range are actually up?

- **Ping sweep (ICMP echo)**: quick, but firewalls often block ICMP, so an empty result does not mean "nothing there".
- **ARP scan**: reliable on a local network segment.
- **TCP SYN / ACK ping** to common ports: finds hosts that ignore ICMP.

When a host is known up but blocks ping, `-Pn` tells nmap to skip discovery and scan it anyway. Treating a silent host as dead is a classic way to lose a target.

## Port scanning

The sequence I use, and why:

1. **All TCP ports, fast, open only** (`-p- --min-rate ... --open`). Find what is open before spending time on anything.
2. **Version and default scripts on the open ports only** (`-sV -sC -p <those ports>`). Running these across all 65535 ports wastes the one thing you do not have in the exam: time.
3. **Top UDP ports** (`-sU --top-ports`). Catches SNMP, DNS, TFTP.

Scan types worth knowing:

- **SYN scan** (`-sS`, needs root): "half-open", does not complete the handshake. Fast and the default when privileged.
- **Connect scan** (`-sT`): completes the handshake, used when you cannot go raw.
- **UDP scan** (`-sU`): slow because no response is ambiguous (open or filtered).

## Service and OS detection

- `-sV` probes each open port and reads the banner to name the service and version. Every version is a lead for [vulnerability assessment](04-vulnerability-assessment.md) and searchsploit.
- `-O` guesses the OS from TCP/IP stack behaviour. Treat it as a guess, not a fact.

## Nmap Scripting Engine (NSE)

`-sC` runs the default script set; `--script <name or category>` runs specific ones. Categories include `default`, `safe`, `discovery`, `auth`, `vuln`. The `vuln` category flags known issues, but confirm them, do not trust them blindly.

## Firewall detection and evasion

Useful to understand, used sparingly in a lab: fragmentation (`-f`), decoys (`-D`), source port (`--source-port`), timing control. A `filtered` result usually means a firewall dropped the probe rather than the port being closed.

## Timing and output

- Timing templates `-T0` (slowest, stealthiest) to `-T5` (fastest, loudest). `-T4` is the usual lab default.
- Always save output with `-oA <name>`: it writes normal, grepable and XML formats at once. The XML imports into Metasploit; the grepable one lets me pull the open ports for step 2.

## Practice (TryHackMe)

- *Nmap* (free) and *RustScan* for the scanning mechanics.
- Any boot2root room: do host discovery then the full three-step scan before anything else.

## Reminders

- Scan all 65535 TCP ports on the first pass, not just the top 1000.
- A non-standard port still hides a standard service; let `-sV` tell you what it is.
- Do not skip UDP.
- Save everything. The scan you skim is the one you come back to.
