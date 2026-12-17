# nmap

Everything I use from nmap, grouped by the question I am trying to answer. Lab targets only. `<t>` = target IP or range.

## The flow I follow

```bash
# 1. who is alive
sudo nmap -sn 10.10.10.0/24 -oA disc
# 2. every TCP port on each live host, fast
sudo nmap -p- --min-rate 1000 -T4 -n -Pn <t> -oA allports
# 3. versions and default scripts only on the open ports
ports=$(grep -oE '[0-9]+/open' allports.gnmap | cut -d/ -f1 | paste -sd,)
sudo nmap -sV -sC -p "$ports" -n -Pn <t> -oA detail
# 4. top UDP ports
sudo nmap -sU --top-ports 50 -n -Pn <t> -oA udp
```

Why in this order: a full `-sV -sC` on all 65535 ports takes forever. Find the open ports first, then spend time only on them.

## Host discovery

| Option | What it does |
|---|---|
| `-sn` | no port scan, discovery only (ping sweep) |
| `-Pn` | skip discovery, treat every host as up (use when ping is blocked) |
| `-PE` / `-PP` / `-PM` | ICMP echo / timestamp / netmask |
| `-PS22,80,443` | TCP SYN to these ports |
| `-PA80` | TCP ACK |
| `-PU53` | UDP |
| `-PR` | ARP (default and most reliable on the local network) |
| `-n` / `-R` | never / always do reverse DNS |
| `-iL hosts.txt` | targets from a file |
| `--exclude 10.10.10.1` | skip a host |

Run as root: without root nmap cannot send raw packets and falls back to slower, noisier methods.

Other ways to find hosts on a local network: `sudo arp-scan -l`, `sudo netdiscover -r 10.10.10.0/24`, `fping -a -g 10.10.10.0/24 2>/dev/null`.

## Scan types

| Option | Name | Notes |
|---|---|---|
| `-sS` | SYN ("half-open") | default as root; fast, does not complete the handshake |
| `-sT` | TCP connect | default without root; full handshake, shows in app logs |
| `-sU` | UDP | slow; `open\|filtered` is common because UDP often gives no answer |
| `-sA` | ACK | does not find open ports: maps firewall rules (filtered vs unfiltered) |
| `-sN` / `-sF` / `-sX` | Null / FIN / Xmas | odd flag combinations; useful to understand how stacks and firewalls react |

Port states: `open`, `closed` (host answered, nothing listening), `filtered` (no answer or ICMP error: a firewall), `unfiltered`, `open|filtered`, `closed|filtered`.

## Choosing ports

```bash
-p 22,80,443       # these
-p 1-1000          # a range
-p-                # all 65535
-p U:53,161,T:80   # mix UDP and TCP (with -sU -sS)
-F                 # fast: top 100
--top-ports 1000   # the 1000 most common (the default)
```

## Services and OS

| Option | What it does |
|---|---|
| `-sV` | probe open ports for service and version |
| `--version-intensity 0-9` | lighter or more thorough probing (default 7) |
| `-O` | OS detection (needs at least one open and one closed port) |
| `-A` | `-sV -sC -O --traceroute` together: handy but slow and loud |

The port number is a hint, `-sV` is the truth: a web server on 2222 or SSH on 8080 is common in labs.

## NSE scripts

```bash
-sC                                   # the "default" category (safe and useful)
--script ftp-anon,http-title <t>      # specific scripts
--script "smb-enum-*" -p445 <t>       # wildcard (careful: a bare "smb-*" also pulls in brute and dos scripts)
--script vuln -p445 <t>               # category: known vulnerability checks
--script http-enum -p80 <t>           # common web paths
--script-args http.useragent="lab" ...
--script-help smb-os-discovery        # what a script does
ls /usr/share/nmap/scripts/ | grep smb   # what is available
sudo nmap --script-updatedb
```

Categories: `default`, `safe`, `discovery`, `version`, `vuln`, `auth`, `brute`, `intrusive`, `exploit`, `dos`. On a lab I stay with `default`, `safe`, `discovery` and `vuln` unless I know why I need more. Never `dos`.

Scripts I use most:

| Service | Scripts |
|---|---|
| FTP | `ftp-anon`, `ftp-syst` |
| SSH | `ssh2-enum-algos`, `ssh-auth-methods` |
| HTTP | `http-title`, `http-headers`, `http-methods`, `http-enum`, `http-robots.txt` |
| SMB | `smb-os-discovery`, `smb-protocols`, `smb-security-mode`, `smb-enum-shares`, `smb-enum-users`, `smb-vuln-ms17-010` |
| DNS | `dns-zone-transfer --script-args dns-zone-transfer.domain=lab.test` |
| SNMP | `snmp-info`, `snmp-sysdescr` (with `-sU -p161`) |
| MySQL | `mysql-info`, `mysql-empty-password` |

## Timing and performance

| Option | Effect |
|---|---|
| `-T0` ... `-T5` | paranoid, sneaky, polite, normal (T3, default), aggressive (T4), insane |
| `--min-rate 1000` | at least 1000 packets per second |
| `--max-retries 1` | give up sooner on silent ports |
| `--host-timeout 5m` | skip hosts that take too long |
| `--scan-delay 1s` | wait between probes |

`-T4` is fine on lab networks. `-T5` and high `--min-rate` can miss ports on slow or overloaded targets: if a result looks too empty, scan again more slowly.

## Output

```bash
-oN scan.txt       # normal (what you see on screen)
-oG scan.gnmap     # greppable: one line per host
-oX scan.xml       # XML: for Metasploit (db_import) and other tools
-oA scan           # all three: scan.nmap, scan.gnmap, scan.xml
-v / -vv           # show open ports as they are found
--open             # show only open ports
--reason           # why nmap decided a state
```

Useful greps on the `.gnmap` file:

```bash
grep "Up" disc.gnmap | cut -d' ' -f2 > live.txt           # live hosts
grep "445/open" detail.gnmap | cut -d' ' -f2              # hosts with SMB
grep -oE '[0-9]+/open/tcp//[^/]*' detail.gnmap            # port and service
```

## Firewalls and IDS (concepts)

The course covers how scans look to a firewall or IDS. What to remember:

- `-sA` and comparing `filtered` vs `closed` tells me whether a firewall is there.
- Options exist to fragment packets (`-f`), change the source port (`--source-port 53`), pad packets (`--data-length`), add decoy sources (`-D`) and slow down (`-T1`, `--scan-delay`). They are about understanding detection; in a lab I only use them when the exercise is about that.
- A scan that suddenly returns everything `filtered` after a while may mean I triggered rate limiting: slow down.

## Mistakes I want to avoid

- Trusting an empty ping sweep: hosts that block ICMP look dead. Retry with `-Pn` or port-based discovery.
- Forgetting UDP: SNMP (161) and TFTP (69) only show with `-sU`.
- Not saving output: always `-oA`, so I can grep and import it later.
- Running `-A -p-` on a whole /24 and waiting an hour.
