# Web application testing

Commands for a web port (80/443/8080/...). The companion to [notes/10](../notes/10-web-http.md). For passive website recon (crt.sh, dorks, Wayback) see [recon.md](recon.md); this is attacking a live web port in a lab. `<url>` = `http://<t>` (or https).

## 1. Fingerprint the stack

```bash
whatweb <url>                 # server, CMS, framework, languages
curl -sI <url>                # response headers: Server, X-Powered-By, Set-Cookie
curl -s <url> | grep -iE "generator|comment|<!--"   # meta generator, HTML comments
```

Also open the page and read: source, linked JS (endpoints, keys), `robots.txt`, `sitemap.xml`.

## 2. Known issues

```bash
nikto -h <url>                # outdated software, dangerous files, misconfig. Noisy but fast.
```

## 3. Content discovery (directories and files)

Where admin panels, backups, `.git`, `.env` turn up. The exam leans on this.

```bash
gobuster dir -u <url> -w /usr/share/seclists/Discovery/Web-Content/common.txt -x php,txt,html,bak
feroxbuster -u <url> -w /usr/share/seclists/Discovery/Web-Content/common.txt
ffuf -u <url>/FUZZ -w /usr/share/seclists/Discovery/Web-Content/common.txt -e .php,.txt
```

**Soft 404s**: if the site returns 200 for missing pages, filter by size/words or brute-forcing is useless.
```bash
ffuf -u <url>/FUZZ -w <wordlist> -fs <size-of-a-known-404>     # filter that size
```

## 4. Virtual hosts and subdomains (when a hostname matters)

```bash
ffuf -u <url> -H "Host: FUZZ.<domain>" -w <subdomains.txt> -fs <baseline-size>
gobuster vhost -u <url> --domain <domain> -w <subdomains.txt> --append-domain
```
Add discovered hostnames to `/etc/hosts` so the app serves the right vhost.

## 5. CMS / WordPress

```bash
whatweb <url>                               # detect the CMS and version
wpscan --url <url> --enumerate vp,u         # vulnerable plugins + users
wpscan --url <url> --enumerate ap,at,u      # all plugins/themes/users (slower)
# login brute-force ONLY where the rules allow it, with a found user list
wpscan --url <url> -U users.txt -P <wordlist>
```
Plugins are usually the weak point, not the core. Usernames found here feed a login attack.

## 6. Reading requests by hand

```bash
curl -s -X OPTIONS <url> -i          # which methods are allowed
curl -s <url>/path -i                # status, headers, body
```
For anything manual (repeat, tamper, decode), use Burp Suite's proxy + repeater.

## Reminder

A web pass on **every** web port, even on a high one. Fingerprint → nikto → content discovery → read the obvious files → if CMS, enumerate it properly. Record every path and finding with evidence.
