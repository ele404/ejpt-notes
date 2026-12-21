# Workflow

The order I follow on every target. The point is not to skip steps under time pressure: most "stuck" moments are an enumeration step done too fast.

> For exam day, the condensed decision tree is in [exam-field-guide.md](exam-field-guide.md): first command per phase, what to read, where the follow-ups are. This file is the reasoning behind it.

## 0. Before anything

- Write the scope at the top of my notes: which networks and hosts are in scope, which are not, how long I have.
- Connect to the lab (VPN or in-browser), confirm I can reach the target network (`ping`, or a quick `nmap -sn`).
- Start a notes file per host. One folder per engagement, one file per host.

## 1. Find the hosts

- Ping sweep of the range to see what is up.
- If hosts block ping, do not trust an empty result: scan a few common ports with `-Pn` instead.
- Record every live IP before touching any single host.

## 2. Scan each host

- Fast scan of all TCP ports first (just which are open).
- Then version and default scripts on the open ports only. Running scripts on all 65535 ports wastes the one resource you do not have: time.
- Note the OS guess, but treat it as a guess.
- UDP is easy to forget. A quick scan of the top UDP ports often finds SNMP, TFTP or DNS.

## 3. Enumerate every service

This is where exams are won or lost. For each open port, ask: what is this, what version, what can I read without credentials?

- Go service by service. The per-domain notes have the commands.
- Web ports get their own, deeper pass (directory discovery, technologies, CMS).
- Write down everything, including versions: you will need them for `searchsploit` and for the report.

## 4. Look for a way in

- Match versions against known vulnerabilities (`searchsploit`, vendor advisories).
- Check for default and weak credentials on services that have logins.
- For web apps, test the common issues for whatever the app is.
- Read an exploit before running it. Understand what it does.

## 5. After access

- Find out who I am and what the machine is (user, privileges, OS, patch level).
- Look for credentials, config files and other hosts the machine can reach.
- Note anything that lets me reach a network I could not reach before: that is usually the point of the next stage (pivoting).

## 6. Notes and report

- Keep notes as I go, not at the end. Screenshots or copied output for anything I will need to prove.
- Each finding: where it is, how I found it, what it allows, how to fix it.
- The [writeup template](../writeups/TEMPLATE.md) matches this structure.

## The rule I keep forgetting

When stuck, the answer is almost always "enumerate more", not "find a cleverer exploit". Go back to step 3 and look at the service I skimmed.
