# Passive and active reconnaissance

**Passive**: learning about a target without sending it a single packet: public records, search engines, third-party databases. **Active**: interacting with the target's systems (DNS queries to its servers, scans, web requests). Active recon needs authorization; in a lab the scope tells me what is allowed.

Examples use `example.com` and lab ranges. `zonetransfer.me` is a public domain made for practising DNS recon, including zone transfers.

## Passive

### Website and technologies

```bash
whatweb http://example.com             # CMS, server, frameworks (this one is active: it makes requests)
```

- Wappalyzer / BuiltWith (browser extension / website): technology stack from the page.
- `robots.txt` and `sitemap.xml`: directories the owner does not want indexed are often the interesting ones.
- Wayback Machine (web.archive.org): old pages, removed files, old endpoints.
- Page source: comments, JavaScript files, API paths, email addresses, generator meta tags.

### WHOIS and DNS from public sources

```bash
whois example.com          # registrar, dates, name servers, sometimes contacts
whois 203.0.113.10         # who owns an IP range (here a documentation address; use the target's)
```

- DNSDumpster (dnsdumpster.com): DNS records and a map of hosts.
- Certificate transparency, crt.sh: every TLS certificate issued for the domain, which reveals subdomains.

```bash
curl -s "https://crt.sh/?q=%25.example.com&output=json" | jq -r '.[].name_value' | sort -u
```

### Search engines (Google dorks)

| Operator | Example | Finds |
|---|---|---|
| `site:` | `site:example.com` | pages of that domain |
| `site:*.example.com -site:www.example.com` | | subdomains other than www |
| `filetype:` / `ext:` | `site:example.com filetype:pdf` | documents (and their metadata) |
| `inurl:` | `inurl:admin site:example.com` | words in the URL |
| `intitle:` | `intitle:"index of"` | directory listings |
| `"..."` | `"@example.com" site:example.com` | exact phrases, email address formats |

The Google Hacking Database (exploit-db.com/google-hacking-database) collects dorks by category.

### People, emails, subdomains

```bash
theHarvester -d example.com -b duckduckgo,crtsh    # emails, hosts, subdomains from public sources
sublist3r -d example.com                           # subdomains from search engines
```

Leaked credential databases (e.g. haveibeenpwned) can tell whether a domain's emails appeared in breaches; in a real engagement this is part of the scope discussion.

### WAF detection

```bash
wafw00f http://example.com     # is there a web application firewall in front? (active, but light)
```

## Active

### DNS against the target's servers

```bash
dig example.com ANY
dig example.com NS +short ; dig example.com MX +short ; dig example.com TXT +short
dig -x 10.10.10.5                    # reverse lookup
host -t ns zonetransfer.me
dig axfr zonetransfer.me @nsztm1.digi.ninja    # zone transfer: the whole zone if allowed
dnsrecon -d zonetransfer.me -t axfr
dnsenum zonetransfer.me              # records, zone transfer attempt, subdomain brute force
fierce --domain zonetransfer.me
```

A successful zone transfer gives every host name in the zone at once: it is a finding in itself (the server should only allow it to its secondaries).

Subdomain brute force against the DNS server:

```bash
gobuster dns --do example.com -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt
# gobuster 3.7+ uses --do (--domain); older versions used -d. Check with: gobuster dns --help
dnsrecon -d example.com -D wordlist.txt -t brt
```

My own [reconmap](https://github.com/ele404/reconmap) `dns` command does records, zone transfer and subdomain brute force in one pass, plus crt.sh with `--passive`.

### Host discovery and port scanning

See [nmap.md](nmap.md). Short version:

```bash
sudo nmap -sn 10.10.10.0/24
sudo arp-scan -l                   # local network
sudo nmap -p- --min-rate 1000 -n -Pn <t>
```

### Banner grabbing

```bash
nc -nv 10.10.10.5 21               # FTP, SMTP, POP3 send a banner when you connect
curl -I http://10.10.10.5/         # HTTP server header
nmap -sV -p 22 10.10.10.5
```

### Web content discovery

```bash
gobuster dir -u http://10.10.10.5/ -w /usr/share/wordlists/dirb/common.txt -x php,txt,bak
ffuf -u http://10.10.10.5/FUZZ -w /usr/share/wordlists/dirb/common.txt
nikto -h http://10.10.10.5/
```

### Mirroring a website (to read it offline)

```bash
httrack http://10.10.10.5/ -O site-copy
wget -m -np http://10.10.10.5/
```

## Checklist

- [ ] whois, DNS records, name servers
- [ ] crt.sh / DNSDumpster for subdomains
- [ ] dorks: subdomains, documents, login pages, listings
- [ ] technologies (whatweb, Wappalyzer), WAF (wafw00f)
- [ ] zone transfer attempt on each name server
- [ ] subdomain brute force
- [ ] live hosts, then the [nmap flow](nmap.md)
- [ ] banners and versions for every open port
- [ ] write down everything with the source: it ends up in the report
