# Assessment Methodologies

Exam weight: see [exam facts](../exam-facts.md#format-and-rules).

Information gathering, scanning, enumeration, vulnerability identification. This is the foundation: the other domains depend on doing this well.

> **Course-module notes for this domain:** [01 Information Gathering](../notes/01-information-gathering.md) · [02 Footprinting and Scanning](../notes/02-footprinting-scanning.md) · [03 Enumeration](../notes/03-enumeration.md) · [04 Vulnerability Assessment](../notes/04-vulnerability-assessment.md) · [05 Auditing Fundamentals](../notes/05-auditing-fundamentals.md). This page is the domain-level summary; the `notes/` files are the detailed study notes per course module.

## Scoping and reconnaissance

- **Passive first**: what can I learn without touching the target? DNS records, certificate transparency logs (crt.sh), public info. For the exam the target is a lab network, so this is short, but the habit matters.
- **Active recon**: host discovery, then port scanning, then service enumeration. One feeds the next.

## Host discovery

- Ping sweep across the range.
- If ICMP is blocked, discovery by common ports instead of trusting an empty ping result.
- Goal: a confirmed list of live hosts before scanning any single one.

## Port scanning (nmap)

The sequence I use:

1. **All TCP ports, open only, fast**: find what is open quickly.
2. **Version and default scripts on the open ports**: `-sV -sC` against the specific open ports, not `-p-`.
3. **Top UDP ports**: a quick UDP pass catches SNMP, DNS and TFTP.

Things worth remembering:
- `-Pn` when the host is known up but blocks ping, so nmap does not skip it.
- `--open` to hide closed ports in the output.
- Save output (`-oA`) so I can grep it later and put it in the report.

My own tool [reconmap](https://github.com/ele404/reconmap) wraps this three-phase flow, but in the exam I use nmap directly.

## Service enumeration

The core skill. For each service: identify it, get the version, see what is readable without credentials. Detailed per service in the other domain files, but the mindset:

- Every version number is a lead for `searchsploit` and advisories.
- Many services leak information before any login: SMB shares, SNMP, NFS exports, FTP anonymous, SMTP user verification.
- Write it all down. The thing you skim is the thing you come back to in two hours.

## Vulnerability identification

- Match versions to known vulnerabilities with `searchsploit` and vendor advisories.
- Nmap's `--script vuln` and category scripts can flag issues, but confirm them, do not trust them blindly.
- Judge impact: a critical vuln on an unreachable service matters less than a medium on the main app. The exam asks you to evaluate criticality, not just find issues.

## Common first-pass checklist

- [ ] All live hosts recorded
- [ ] All TCP ports scanned (not just top 1000)
- [ ] Versions captured for every open service
- [ ] Top UDP ports checked
- [ ] Web ports queued for a deeper pass
- [ ] Anonymous / unauthenticated access tested on FTP, SMB, NFS, SNMP
- [ ] Versions run through searchsploit
