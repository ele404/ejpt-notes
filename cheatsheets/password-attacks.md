# Password attacks

Online guessing and offline cracking. **Online guessing only where the engagement or exam rules allow it**, and mind account lockouts. Offline cracking is on hashes I already captured. Lab targets only. Companion to [notes/06](../notes/06-system-host-based-attacks.md) and [notes/09](../notes/09-post-exploitation.md).

Cheaper than guessing: unauthenticated enumeration first. A valid username list (from SMB, SMTP, a web app) makes everything below far faster.

## Wordlists

```bash
# rockyou is the default starting point
ls /usr/share/wordlists/rockyou.txt       # gunzip it first if needed
# SecLists for usernames, directories, and targeted lists
ls /usr/share/seclists/
```

## Online guessing (hydra), where allowed

```bash
# SSH
hydra -l <user> -P <wordlist> ssh://<t>
# FTP
hydra -L users.txt -P <wordlist> ftp://<t>
# HTTP POST login form: the :fail-string is text shown on a failed login
hydra -l admin -P <wordlist> <t> http-post-form \
  "/login:username=^USER^&password=^PASS^:Invalid credentials"
```
`-l` one user, `-L` a user list; `-p` one password, `-P` a list. Start small; watch for lockouts.

## Identify a hash

```bash
hashid '<hash>'                 # or hash-identifier
# shape hints: $1$ MD5crypt, $6$ SHA-512crypt (Linux shadow), 32 hex = likely NTLM/MD5
```

## Offline cracking (John)

```bash
# Linux shadow: combine passwd + shadow, then crack
unshadow passwd.txt shadow.txt > unshadowed.txt
john --wordlist=/usr/share/wordlists/rockyou.txt unshadowed.txt
john --show unshadowed.txt

# a specific format (e.g. raw NTLM)
john --format=NT --wordlist=rockyou.txt hashes.txt
```

## Offline cracking (hashcat)

Mode (`-m`) picks the algorithm; attack `-a 0` = wordlist.

```bash
hashcat -m 1800 -a 0 hashes.txt rockyou.txt   # 1800 = sha512crypt (Linux $6$)
hashcat -m 1000 -a 0 hashes.txt rockyou.txt   # 1000 = NTLM
hashcat -m 0    -a 0 hashes.txt rockyou.txt   # 0    = raw MD5
hashcat --show -m 1000 hashes.txt
```
Common modes: 0 MD5, 100 SHA1, 1000 NTLM, 1800 sha512crypt, 3200 bcrypt, 500 md5crypt.

## Pass-the-Hash (no cracking needed)

If you have an NTLM hash, authenticate with the hash itself:
```bash
crackmapexec smb <t> -u <user> -H <NTLM-hash>
evil-winrm -i <t> -u <user> -H <NTLM-hash>
```
See [notes/06](../notes/06-system-host-based-attacks.md). This is why dumping hashes matters even when they will not crack.

## Reminder

Enumerate valid usernames first. Crack offline when you can (quiet, no lockouts). Reused credentials move you between hosts: try every found password everywhere.
