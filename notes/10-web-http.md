# 10 - Web Applications and HTTP

The web training grew in the [March 2026 eJPT update](../exam-facts.md#what-changed-in-march-2026), so this matters more than it used to. The foundation is understanding HTTP itself, then enumerating and testing the app on top of it. Authorized targets only.

## HTTP, the protocol everything rides on

- **Stateless request/response**: the client sends a request, the server answers, and the server remembers nothing between them on its own. State is bolted on with cookies and sessions.
- **A request** has a method, a path, headers and sometimes a body:
  - Methods: `GET` (fetch), `POST` (submit), `PUT`/`DELETE` (REST), `HEAD` (headers only), `OPTIONS` (what's allowed).
  - Headers carry `Host`, `User-Agent`, `Cookie`, `Authorization`, content type.
- **A response** has a status code, headers and a body:
  - `2xx` success, `3xx` redirect, `4xx` client error (401 auth needed, 403 forbidden, 404 not found), `5xx` server error.
  - Headers leak a lot: `Server`, `X-Powered-By`, `Set-Cookie`, security headers (or their absence).
- **HTTPS** is HTTP inside TLS: same protocol, encrypted transport. The certificate itself is recon (names, subdomains, validity).

Read raw requests and responses with `curl -v`, or in Burp Suite's proxy. Being comfortable reading them is half the web skill.

## Enumerating a web server

For every web port found in [02](02-footprinting-scanning.md)/[03](03-enumeration.md):

- **Fingerprint**: server, framework, CMS, languages. `whatweb`, Wappalyzer, the response headers.
- **Nikto**: quick scan for known issues, dangerous files, outdated software, misconfigurations. Noisy but fast.
- **Content discovery (directory/file brute-force)**: find pages and endpoints not linked anywhere. `gobuster dir`, `ffuf`, `feroxbuster` with a wordlist (SecLists). This is where admin panels, backups and `.git` directories turn up, and the exam leans on it.
- **The obvious files**: `robots.txt`, `sitemap.xml`, `/.git/`, comments in page source, JavaScript for endpoints and keys.

```bash
whatweb http://TARGET
nikto -h http://TARGET
gobuster dir -u http://TARGET -w /usr/share/seclists/Discovery/Web-Content/common.txt -x php,txt,html
```

## CMS testing

A lot of real sites run a CMS; WordPress above all.

- **Identify** the CMS and version (whatweb, the HTML, `/wp-login.php`, `/wp-content/`).
- **WPScan** enumerates WordPress: version, plugins, themes, users, and known vulnerabilities for each. Plugins are usually the weak point, not the core.
- The path is familiar: version → known vulnerability → exploit, or weak credentials on the login where testing is allowed.

```bash
wpscan --url http://TARGET --enumerate vp,u      # vulnerable plugins and users
```

## Common web risks to recognise

The course introduces the OWASP-style risk categories: injection (SQLi, command injection), broken authentication, broken access control, XSS, security misconfiguration, sensitive data exposure. The eJPT stays at the introductory level: recognise them, find the obvious cases, use the standard tool. Deeper web testing is the next certification's territory.

## Commands

All the commands for this module are in [cheatsheets/web.md](../cheatsheets/web.md).

## Tooling note

Burp Suite (Community) is the hub for anything manual: proxy, repeater, decoder. Install it, learn the proxy and repeater tabs. For the exam, `curl`, `gobuster`/`ffuf`, `nikto` and `wpscan` cover most of what is asked.

## Practice (TryHackMe)

- *Web Enumeration*, *Nikto*, *Gobuster* rooms.
- *OWASP Top 10* and *Vulnversity* for hands-on web findings.
- *Burp Suite* basics module.

## Reminders

- Read raw HTTP requests and responses; do not treat the browser as the only view.
- Content discovery on every web port, with a real wordlist.
- Identify the CMS, then enumerate its plugins/version with the right tool.
- Headers and `robots.txt` are free information.
