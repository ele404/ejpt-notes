# Tools index

Every tool these notes use, by phase, with what it is for and the cheatsheet that has the commands. Standard Kali tools; my own tools live in separate repositories and are for the portfolio, not the exam. Authorized use only.

## Reconnaissance → [cheatsheets/recon.md](cheatsheets/recon.md)

| Tool | For |
|---|---|
| whois | domain and IP-range ownership |
| dig / nslookup / host | DNS records, zone transfer (AXFR) |
| dnsrecon / dnsenum / fierce | DNS and subdomain enumeration |
| theHarvester | emails, subdomains, hosts from public sources |
| whatweb | web technology fingerprint |
| wafw00f | detect a web application firewall |
| crt.sh (web) | subdomains from certificate transparency |

## Scanning → [cheatsheets/nmap.md](cheatsheets/nmap.md)

| Tool | For |
|---|---|
| nmap | host discovery, port/version/OS detection, NSE scripts |
| rustscan | fast port sweep, hands off to nmap |

## Service enumeration → [cheatsheets/enumeration.md](cheatsheets/enumeration.md)

| Tool | For |
|---|---|
| enum4linux | broad SMB/Windows enumeration |
| smbclient / smbmap | list and read SMB shares, check access |
| crackmapexec | validate creds and enumerate across SMB hosts |
| snmpwalk / onesixtyone | SNMP community strings and MIB dump |
| showmount / rpcinfo | NFS exports and RPC services |
| ldapsearch | LDAP anonymous bind |

## Web → [cheatsheets/web.md](cheatsheets/web.md)

| Tool | For |
|---|---|
| nikto | known issues, dangerous files, misconfig |
| gobuster / ffuf / feroxbuster | directory, file and vhost discovery |
| wpscan | WordPress version, plugins, users |
| curl | read raw requests/responses, methods, headers |
| Burp Suite | manual request tampering (proxy, repeater) |

## Vulnerability assessment → [notes/04](notes/04-vulnerability-assessment.md)

| Tool | For |
|---|---|
| searchsploit | offline Exploit-DB search by product/version |
| nmap `--script vuln` | flag known issues (then confirm) |
| Nessus | automated vulnerability scan with CVEs/severity |

## Exploitation and framework → [cheatsheets/metasploit.md](cheatsheets/metasploit.md)

| Tool | For |
|---|---|
| msfconsole | the framework: modules, sessions, database |
| msfvenom | generate standalone payloads |
| searchsploit | find and adapt public exploits |
| netcat | listeners, bind/reverse shells, banner grabbing |

## Password attacks → [cheatsheets/password-attacks.md](cheatsheets/password-attacks.md)

| Tool | For |
|---|---|
| hydra | online guessing (where allowed) |
| john / hashcat | offline hash cracking |
| unshadow | combine passwd + shadow for cracking |
| hashid / hash-identifier | identify a hash type |

## Privilege escalation → [cheatsheets/privilege-escalation.md](cheatsheets/privilege-escalation.md)

| Tool | For |
|---|---|
| LinPEAS / WinPEAS | automated local enumeration |
| GTFOBins (web) | abusing SUID / sudo binaries |
| find / sudo -l | manual Linux privesc checks |

## Post-exploitation, transfer, pivoting → [cheatsheets/file-transfer.md](cheatsheets/file-transfer.md), [cheatsheets/shells-and-pivoting.md](cheatsheets/shells-and-pivoting.md)

| Tool | For |
|---|---|
| python3 -m http.server | serve files to a target |
| certutil / Invoke-WebRequest | download onto a Windows target |
| impacket (smbserver, psexec…) | SMB transfer and authenticated exec |
| proxychains | run tools through a SOCKS pivot |
| socat / netcat | relays, port forwards, upgraded shells |
