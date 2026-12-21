# Privilege escalation

From a low-privileged shell to root / SYSTEM, on an authorized lab host. Enumerate first, then match a finding to a technique. Companion to [notes/06](../notes/06-system-host-based-attacks.md) and [notes/09](../notes/09-post-exploitation.md). For the Linux first-five-minutes enumeration see also [linux.md](linux.md) section 10.

Upgrade the shell to a proper TTY before any of this ([shells-and-pivoting.md](shells-and-pivoting.md)).

## Linux — enumerate

```bash
id ; sudo -l                                   # what I can run as root
find / -perm -4000 -type f 2>/dev/null         # SUID binaries
getcap -r / 2>/dev/null                         # file capabilities
cat /etc/crontab ; ls -la /etc/cron.*           # scheduled jobs
uname -a                                         # kernel version (for kernel exploits)
# automate, then read the output
./linpeas.sh | tee linpeas.txt
```

## Linux — the common wins

- **sudo rule** on a program that can spawn a shell or run commands → check [GTFOBins](https://gtfobins.github.io/) for that binary's `sudo` entry.
- **SUID binary** that is unusual or on GTFOBins → GTFOBins `suid` entry.
- **Writable cron script** running as root → put your command in it, wait for the next tick.
- **Writable `/etc/passwd`**, exposed private key, or credentials in a config/history file.
- **PATH hijack**: a root script calling a binary by name with a writable PATH entry.
- **Kernel exploit**: match `uname -a` to a known one (last resort; can crash the box).

GTFOBins is the lookup for "I can run X as root / X is SUID, now what".

## Windows — enumerate

```cmd
whoami /priv                        :: enabled privileges (SeImpersonate = token attacks)
whoami /groups
systeminfo                          :: OS, patch level (for kernel exploits)
net user ; net localgroup administrators
```
```powershell
# automate, then read
.\winPEAS.exe
```

## Windows — the common wins

- **Token impersonation**: `SeImpersonatePrivilege` / `SeAssignPrimaryTokenPrivilege` enabled (common on service accounts) → the "Potato" family to get SYSTEM.
- **UAC bypass**: a filtered admin token → full token (e.g. UACMe).
- **Unquoted service path** with a writable folder in the path.
- **Weak service permissions**: a service you can reconfigure to run your binary.
- **AlwaysInstallElevated** registry keys set → install an MSI as SYSTEM.
- **Stored credentials**: unattended install files, saved creds, registry.
- **Kernel exploit**: match `systeminfo` + missing patches (last resort).

## After escalating

Confirm (`id` / `whoami`), then re-enumerate as the new user: dump hashes, read now-readable files, look for the next host ([notes/09](../notes/09-post-exploitation.md)).

## Reminder

Enumerate before reaching for an exploit. On Linux the four checks are `sudo -l`, SUID, cron, kernel. On Windows start with `whoami /priv` and `systeminfo`. GTFOBins and the PEAS scripts do most of the spotting; you decide.
