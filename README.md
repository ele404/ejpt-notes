# ejptv2-notes

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Cert](https://img.shields.io/badge/cert-eJPT%20%7C%20INE%20PTS-1f6feb)
![Focus](https://img.shields.io/badge/focus-cloud%20security-0aa)

My study notes for the INE eJPT (Junior Penetration Tester) certification: methodology and command references by exam domain. Lab write-ups will follow: [none is published yet](writeups/README.md). Public so I can find them from any machine, and as a record of how I prepare.

> **No exam content here.** These are my own notes from training material, public documentation and retired labs. Nothing in this repository comes from the certification exam, and I do not share exam questions, flags or answers. Write-ups will cover only retired machines and labs I built myself, never active targets.

## Contents

- [Study roadmap](roadmap.md) — phase-by-phase plan with practice rooms
- [Study notes by module](#study-notes-by-module) (01-12) · [by exam domain](#why-this-exists)
- [Cheatsheets](#cheatsheets) · [Tools index](tools.md)
- [Exam facts](exam-facts.md) · [On exam day](#on-exam-day) · [Quick recall](quick-recall.md)
- [From eJPT to the cloud](cloud/ejpt-to-cloud.md) — where I am taking this next
- Method: [workflow](methodology/00-workflow.md) · [mistakes log](methodology/mistakes-log.md)

## Method at a glance

<img src="assets/methodology.svg" alt="eJPT methodology flow" width="430">

The same loop on every host: discover, scan, enumerate, exploit, post-exploit, and when a host has a second network interface, [pivot](assets/pivoting.svg) and repeat on the subnet behind it.

## Why this exists

A practical pentest exam is time-limited. What saves time is not raw knowledge, it is having the right command ready and a method you trust, so you do not stare at an open shell wondering what to try next. These notes are built for that: short, organised the way the exam is organised, and honest about what I still get wrong.

The eJPT has four domains, starting from the heaviest:

| Domain | Notes |
|---|---|
| Host and Network Penetration Testing | [domains/host-network-pentesting.md](domains/host-network-pentesting.md) |
| Assessment Methodologies | [domains/assessment-methodologies.md](domains/assessment-methodologies.md) |
| Host and Network Auditing | [domains/host-network-auditing.md](domains/host-network-auditing.md) |
| Web Application Penetration Testing | [domains/web-application-pentesting.md](domains/web-application-pentesting.md) |

Weights, length, number of questions, pass mark and the March 2026 changes are in [exam-facts.md](exam-facts.md), with the official source of each value and the date I last checked it.

## Layout

```
roadmap.md       phase-by-phase study plan with practice rooms
notes/           study notes, one file per course module (01-12)
domains/         the same material summarised by exam domain
exam-facts.md    exam format and rules, each with its official source
cheatsheets/     quick references (nmap, enumeration, web, password attacks, privesc, windows...)
tools.md         every tool by phase, linked to its cheatsheet
methodology/     the method I follow, plus the exam-day field guide
quick-recall.md  one page to skim in the last days
cloud/           how the eJPT fundamentals map to cloud security (my direction)
assets/          diagrams
writeups/        template and index for lab write-ups (none published yet)
scripts/         check_docs.py, the documentation checker
tests/           tests for the checker and for the repository rules
```

Two ways in: `notes/` follows the course module by module (the order I study in), `domains/` groups the same ground by exam domain and weight (the order I revise in). The `notes/` files link down to the cheatsheets for the actual commands.

## Study notes by module

| # | Module | Exam domain |
|---|---|---|
| [01](notes/01-information-gathering.md) | Information Gathering | Assessment Methodologies |
| [02](notes/02-footprinting-scanning.md) | Footprinting and Scanning | Assessment Methodologies |
| [03](notes/03-enumeration.md) | Enumeration | Assessment Methodologies |
| [04](notes/04-vulnerability-assessment.md) | Vulnerability Assessment | Assessment Methodologies |
| [05](notes/05-auditing-fundamentals.md) | Auditing Fundamentals | Auditing |
| [06](notes/06-system-host-based-attacks.md) | System and Host-Based Attacks | Host & Network PT |
| [07](notes/07-metasploit.md) | The Metasploit Framework | Host & Network PT |
| [08](notes/08-exploitation.md) | Exploitation | Host & Network PT |
| [09](notes/09-post-exploitation.md) | Post-Exploitation | Auditing / Host & Network PT |
| [10](notes/10-web-http.md) | Web Applications and HTTP | Web Application PT |
| [11](notes/11-social-engineering.md) | Social Engineering | Host & Network PT |
| [12](notes/12-ai-for-pentesters.md) | Generative AI for Pentesters | Cross-cutting (course added in 2026) |

The notes are written from my own study of the INE PTS course, public documentation and retired labs, in my own words. No slides, transcripts or exam material are copied here.

## Cheatsheets

| File | Content |
|---|---|
| [linux.md](cheatsheets/linux.md) | Linux command line: the LPI Linux Essentials syllabus plus what to check on a Linux target |
| [nmap.md](cheatsheets/nmap.md) | discovery, scan types, NSE scripts, timing, output, my scanning flow |
| [recon.md](cheatsheets/recon.md) | passive and active reconnaissance: DNS, certificate transparency, dorks, banner grabbing |
| [enumeration.md](cheatsheets/enumeration.md) | per-service enumeration commands: SMB, FTP, SNMP, NFS, SMTP, databases, LDAP |
| [web.md](cheatsheets/web.md) | web port testing: fingerprint, Nikto, content discovery, vhosts, WordPress |
| [metasploit.md](cheatsheets/metasploit.md) | database, modules, sessions, Meterpreter, pivoting |
| [password-attacks.md](cheatsheets/password-attacks.md) | online guessing (where allowed) and offline cracking: hydra, John, hashcat, Pass-the-Hash |
| [privilege-escalation.md](cheatsheets/privilege-escalation.md) | Linux and Windows privesc: what to enumerate, common wins, GTFOBins |
| [windows.md](cheatsheets/windows.md) | Windows command line and on-target enumeration (the counterpart to linux.md) |
| [ports.md](cheatsheets/ports.md) | common ports and what to check first |
| [file-transfer.md](cheatsheets/file-transfer.md) | moving files to and from a target |
| [shells-and-pivoting.md](cheatsheets/shells-and-pivoting.md) | stable shells and reaching internal networks |

## On exam day

[methodology/exam-field-guide.md](methodology/exam-field-guide.md) is the one page I plan to keep at hand on exam day, if the [exam rules](exam-facts.md#what-i-can-use-during-the-exam) allow notes: for each phase, the first command to run, what to read in the output, and which file has the follow-ups. It is a decision tree, not a script, because the lab is dynamic.

## How I use it during preparation

1. Read the module note, then do the matching practice. Each note ends with a short list of TryHackMe rooms for that topic.
2. Follow [methodology/00-workflow.md](methodology/00-workflow.md) on every lab, even easy ones, so the method becomes a habit.
3. When I get stuck, I do not add a note "try harder": I add the specific command or idea that unblocked me, in the right module.
4. After each lab I add, honestly, a line in [methodology/mistakes-log.md](methodology/mistakes-log.md) about what I wasted time on. If the lab's rules allow it, it becomes a [write-up](writeups/README.md).

## Practice alongside the notes

Reading is not enough for a practical exam. I pair these notes with hands-on labs, mostly the [TryHackMe Jr Penetration Tester path](https://tryhackme.com/path/outline/jrpenetrationtester), which covers enumeration, exploitation, web and privilege escalation in guided rooms, plus retired HTB and Metasploitable targets. Each module note lists the rooms that fit it. Every lab is a possible write-up: what I found, which tool, what the technique exploits.

## A note on the tools

My own enumeration tools live in separate repositories: [reconmap](https://github.com/ele404/reconmap) and [pentest-scripts](https://github.com/ele404/pentest-scripts). These notes mostly use the standard Kali tools (nmap, nikto, gobuster, hydra, Metasploit and the like), because they are the ones the course teaches, and because an exam is not the place to debug your own code. The custom tools are for building understanding and for the portfolio.

## What never goes in here

Lab VPN configs and keys, configuration files with credentials (`.env`, `credentials.json`, cloud and Terraform state files), raw tool output (`.nmap`, `.gnmap`, `.xml`, captures) and anything taken from a target (`loot/`, hash and credential files). The lesson goes in the notes; the raw output stays on my machine, outside this folder.

The `.gitignore` lists the usual names of these files, but it is a safety net, not a guarantee: it does not see a password pasted into a note, a file with an unusual name, or a file that is already tracked. Read `git diff --staged` before every commit.

## Checks

```
python3 scripts/check_docs.py              # local links, anchors, code blocks, SVG files
python3 scripts/check_docs.py --external   # web links: only a missing page is an error
python3 -m unittest                        # tests of the checker, .gitignore, exam facts in one place
```

Python 3 standard library only. The checks read the notes and never run the commands in them, and they say nothing about whether a command is correct. CI runs them on every pull request and once a month, together with a secret scan.

## Disclaimer

Everything here is for authorized testing only: labs, exams, CTFs, and systems I own or have written permission to test. The techniques are standard and documented; using them against systems you do not have permission to test may be a crime.
