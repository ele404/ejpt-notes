# 01 - Information Gathering

The first phase. I am building a picture of the target before touching anything that matters: domains, IP ranges, hosts, technologies, people, exposed data. The more I know here, the less I guess later.

Two modes:

- **Passive**: collect information without sending anything to the target's own systems. Public records, search engines, third-party databases. Low risk, usually first.
- **Active**: interact with the target directly (query its DNS servers, scan it, request its pages). Needs authorization. In a lab the scope defines what counts as the target.

For the eJPT the target is a lab network, so passive recon is short. The habit still matters: in a real engagement, starting active scans before defining scope is how you end up testing something you were not allowed to touch.

## Scoping first

Before any tool, write down what is in scope: which domains, which IP ranges, how long I have. Everything I collect has to point back to one of those. A finding on an out-of-scope host is not a finding, it is a problem.

## Passive recon

What I am looking for: IP addresses and ranges, domain ownership, subdomains, email addresses and usernames, the technology stack, and anything leaked (credentials, documents, internal hostnames).

- **WHOIS** on the domain and on IP ranges: registrar, dates, name servers, sometimes contact details and the owning organisation of an IP block.
- **DNS from public sources**: DNSDumpster, and certificate transparency logs (crt.sh) which list every TLS certificate issued for a domain and so leak subdomains.
- **Search engines (Google dorks)**: `site:`, `filetype:`, `inurl:`, `intitle:` to find documents, login pages, exposed directories.
- **The website itself**: `robots.txt`, `sitemap.xml`, page source comments, JavaScript files, the Wayback Machine for old pages.
- **theHarvester**: pulls emails, subdomains and hosts from public sources in one run.
- **Netcraft** (sitereport): hosting history and technologies without touching the target.

Commands for all of this are in [cheatsheets/recon.md](../cheatsheets/recon.md).

## Active recon

Still "information gathering", but now sending packets:

- **DNS interrogation**: query the target's name servers directly for records (A, AAAA, MX, NS, TXT, CNAME, SOA).
- **DNS zone transfer (AXFR)**: if a name server allows it, it hands over the whole zone file, i.e. every record it knows. A misconfiguration, and a quick win when it works. Practise on `zonetransfer.me`, a domain made for this.
- **Subdomain enumeration**: brute-force or wordlist-based discovery of subdomains that are not in public records.
- **WAF detection** (wafw00f): is there a web application firewall in front of the app? Changes how later testing behaves.
- **Host discovery and port scanning**: the handoff into the next phase. Covered in [02-footprinting-scanning.md](02-footprinting-scanning.md).

## DNS record types worth knowing

| Record | Resolves to |
|---|---|
| A / AAAA | IPv4 / IPv6 address |
| NS | the domain's name servers |
| MX | mail servers |
| CNAME | an alias to another name |
| TXT | free text (SPF, verification, sometimes leaked info) |
| SOA | the zone's authority record |
| PTR | reverse: IP back to a hostname |

## A simple four-step strategy

1. Define the target and confirm scope.
2. Passive recon: build the initial picture, find the attack surface.
3. Active recon: live hosts, open ports, exposed services.
4. Document as I go, so I do not repeat work later.

## Practice (TryHackMe)

- *Passive Reconnaissance* and *Active Reconnaustance* (Jr Penetration Tester path): the tool-by-tool basics.
- *Google Dorking* and *OSINT* rooms for the passive side.

## Common mistakes to avoid

- Starting scans before defining scope.
- Skipping passive recon and going straight to loud active tools.
- Not writing down what I find, then re-running the same lookups an hour later.
- Trusting a tool's output without confirming it.
