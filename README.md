# ejpt-notes

My study notes for the INE eJPT (Junior Penetration Tester) certification: methodology, command references by exam domain, and lab write-ups. Public so I can find them from any machine, and as a record of how I prepare.

> **No exam content here.** These are my own notes from training material, public documentation and retired labs. Nothing in this repository comes from the certification exam, and I do not share exam questions, flags or answers. Write-ups cover retired machines and labs I built myself, never active targets.

## Why this exists

A pentest exam is open-book but time-limited (the eJPT is a 48-hour practical). What saves time is not raw knowledge, it is having the right command ready and a method you trust, so you do not stare at an open shell wondering what to try next. These notes are built for that: short, organised the way the exam is organised, and honest about what I still get wrong.

The eJPT has four domains, with these weights (INE, 2026):

| Domain | Weight | Notes |
|---|---|---|
| Host and Network Penetration Testing | 35% | [domains/host-network-pentesting.md](domains/host-network-pentesting.md) |
| Assessment Methodologies | 25% | [domains/assessment-methodologies.md](domains/assessment-methodologies.md) |
| Host and Network Auditing | 25% | [domains/host-network-auditing.md](domains/host-network-auditing.md) |
| Web Application Penetration Testing | 15% | [domains/web-application-pentesting.md](domains/web-application-pentesting.md) |

Since the March 2026 update the exam has 45 questions and more weight on reconnaissance and web (Nikto, Gobuster, directory discovery, CMS and WordPress). The 48-hour practical format is unchanged.

## Layout

```
methodology/     the method I follow, from scope to notes
domains/         commands and concepts per exam domain
cheatsheets/     quick references (Linux, nmap, recon, Metasploit, ports, file transfer, shells, pivoting)
writeups/        lab write-ups, structured like a small report
```

## Cheatsheets

| File | Content |
|---|---|
| [linux.md](cheatsheets/linux.md) | Linux command line: the LPI Linux Essentials syllabus plus what to check on a Linux target |
| [nmap.md](cheatsheets/nmap.md) | discovery, scan types, NSE scripts, timing, output, my scanning flow |
| [recon.md](cheatsheets/recon.md) | passive and active reconnaissance: DNS, certificate transparency, dorks, banner grabbing |
| [metasploit.md](cheatsheets/metasploit.md) | database, modules, sessions, Meterpreter, pivoting |
| [ports.md](cheatsheets/ports.md) | common ports and what to check first |
| [file-transfer.md](cheatsheets/file-transfer.md) | moving files to and from a target |
| [shells-and-pivoting.md](cheatsheets/shells-and-pivoting.md) | stable shells and reaching internal networks |

## How I use it during preparation

1. Follow [methodology/00-workflow.md](methodology/00-workflow.md) on every lab, even easy ones, so the method becomes a habit.
2. When I get stuck, I do not add a note "try harder": I add the specific command or idea that unblocked me, under the right domain.
3. After each lab I write a short write-up and, honestly, a line in [methodology/mistakes-log.md](methodology/mistakes-log.md) about what I wasted time on.

## A note on the tools

My own enumeration tools live in separate repositories ([reconmap](https://github.com/ele404/reconmap), [pentest-scripts](https://github.com/ele404/pentest-scripts)). These notes mostly use the standard Kali tools, because that is what an exam environment has, and because an exam is not the place to debug your own code. The custom tools are for building understanding and for the portfolio; the exam runs on nmap, nikto, gobuster, hydra, Metasploit and the like.

## What never goes in here

The `.gitignore` keeps lab VPN configs (`.ovpn`, keys), raw tool output (`.nmap`, `.gnmap`, `.xml`, captures) and anything taken from a target (`loot/`, hash and credential files) out of the repository. The lesson goes in the notes; the raw output stays on my machine.

## Disclaimer

Everything here is for authorized testing only: labs, exams, CTFs, and systems I own or have written permission to test. The techniques are standard and documented; using them against systems you do not have permission to test may be a crime.
