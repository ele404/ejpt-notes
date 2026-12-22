# Host and Network Auditing

Exam weight: see [exam facts](../exam-facts.md#format-and-rules).

Post-exploitation: once you are on a host, what do you learn and gather. Credential harvesting, enumerating information from files, file transfers.

> **Course-module notes for this domain:** [09 Post-Exploitation](../notes/09-post-exploitation.md) is the core. [05 Auditing Fundamentals](../notes/05-auditing-fundamentals.md) covers the audit-and-compliance side (security auditing vs pentest, Lynis, GRC). This page is the domain-level summary.

## Situational awareness

The first questions on any shell:

- Who am I, and what can I do? (current user, groups, privileges)
- What is this machine? (OS, version, patch level, hostname, architecture)
- What is running? (processes, services, scheduled tasks)
- What is the network position? (interfaces, routes, ARP neighbours, listening ports)

On Linux this is `id`, `uname -a`, `/etc/os-release`, `ps`, `ss`/`netstat`, `ip`. On Windows it is `whoami /all`, `systeminfo`, `tasklist`, `ipconfig /all`, `net` commands. Knowing both sides matters: the exam has both.

## Enumerating information from files

A named objective in the updated exam. Look where secrets and useful data sit:

- Config files (web app configs, database connection strings, service configs).
- History files, scripts, scheduled jobs.
- User home directories, readable files owned by others.
- Backup files left in web roots or home directories.
- On Windows: unattended install files, saved credentials, registry locations.

The skill is systematic reading, not luck: go through the likely locations in order.

## Credential harvesting

- Passwords and hashes stored on the machine (local account databases, service configs, saved credentials).
- Reused credentials: a password found on one host often works on another. This is how a single foothold becomes the whole network.
- Hashes get cracked offline or, where the technique and rules allow, reused directly.

Record every credential with where it was found and what it opens.

## File transfers

Moving tools in and loot out, in both directions, is a constant need. Know several methods because a given host blocks some:

- HTTP: a simple server on the attacker side, download from the target.
- SMB: a share on the attacker side (common for Windows targets).
- SCP/SFTP over SSH where available.
- Built-in tools: `wget`, `curl`, `certutil` (Windows), PowerShell downloads.

Note which worked, because you will need the same route again. Keep in mind what is noisy and what is allowed by the exam rules.

## Why this domain matters more than its weight suggests

Auditing is what turns one shell into the whole network. The credentials and reachable hosts you find here feed straight back into pivoting and the next round of exploitation. Enumerate a compromised host as carefully as you enumerated it from outside.
