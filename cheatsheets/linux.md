# Linux command line

The topics of the LPI Linux Essentials 010-160 objectives (version 1.6), checked against the official list, plus the commands I actually use on a box during a lab. The first half is "how Linux works", the second half is "what to look at on a Linux target".

## 1. Shell basics

```bash
echo $SHELL              # which shell I am in
type ls                  # builtin, alias or file?
which nmap               # where a command lives
history                  # previous commands; !42 re-runs number 42, !! the last one
Ctrl+R                   # search history backwards
Ctrl+C / Ctrl+D / Ctrl+L # interrupt / end input (logout) / clear screen
```

Variables and quoting:

```bash
NAME=lab                 # no spaces around =
echo "$NAME"             # double quotes: variables expanded
echo '$NAME'             # single quotes: literal text
echo "today is $(date +%F)"   # command substitution
export TARGET=10.10.10.5      # exported: visible to programs started from this shell
env | sort               # all environment variables
echo $PATH               # where the shell looks for commands
```

Getting help:

```bash
man nmap                 # manual; /word to search, n next, q quit
man -k partition         # search manual page descriptions (same as apropos)
man 5 passwd             # section 5 = file formats (1 commands, 8 admin commands)
ls --help                # short built-in help
info coreutils           # GNU info pages
ls /usr/share/doc/       # extra docs installed with packages
```

## 2. Files and directories

The filesystem tree (FHS):

| Path | What lives there |
|---|---|
| `/` | root of the tree |
| `/home/user` (`~`) | user files; `/root` is root's home |
| `/etc` | system configuration (text files) |
| `/var/log` | logs |
| `/tmp` | temporary files, writable by everyone (sticky bit); often emptied at boot |
| `/var/tmp` | temporary files that survive a reboot (also sticky) |
| `/bin`, `/usr/bin` | commands; `/sbin`, `/usr/sbin` admin commands |
| `/opt` | software installed outside the package manager |
| `/dev` | devices as files (`/dev/sda`, `/dev/null`) |
| `/proc`, `/sys` | kernel and process info, generated on the fly |
| `/boot` | kernel and bootloader |

Moving around and listing:

```bash
pwd                      # where am I
cd /etc ; cd .. ; cd - ; cd ~     # absolute, parent, previous, home
ls -la                   # long list including hidden files (names starting with .)
ls -lh                   # human-readable sizes
ls -lt                   # newest first
ls -R                    # recursive
tree -L 2                # tree view, 2 levels (if installed)
file mystery.bin         # what kind of file is it, from its content
stat notes.txt           # size, owner, permissions, timestamps
```

Absolute path: starts from `/`. Relative path: starts from where I am (`./script.sh`, `../notes`).

Names are case-sensitive: `Notes.txt`, `notes.txt` and `NOTES.TXT` are three different files. `ls -d dir/` lists the directory itself instead of its content (useful with `-l` to see its permissions).

Creating, copying, moving, deleting:

```bash
mkdir -p lab/scans/web   # -p creates the parents too
touch notes.md           # empty file, or update its timestamp
cp file.txt backup/      # copy
cp -r dir/ backup/       # copy a directory
mv old.txt new.txt       # rename (or move)
rm file.txt              # delete; there is no recycle bin
rm -r dir/               # delete a directory and its content
rmdir empty-dir          # only empty directories
ln -s /opt/tool/run.sh run    # symbolic link (a pointer to a path)
ln file.txt hard.txt     # hard link (another name for the same inode)
```

Globbing (the shell expands these before running the command):

```bash
ls *.txt                 # any characters
ls scan?.xml             # exactly one character
ls scan[1-3].xml         # one character from the set
ls {web,smb}.txt         # brace expansion: web.txt smb.txt
```

## 3. Reading and searching text

```bash
cat file                 # whole file
less file                # page through; /search, q quit
head -n 20 file ; tail -n 20 file
tail -f /var/log/syslog  # follow a file as it grows
wc -l file               # count lines (-w words, -c bytes)
sort file ; sort -u file ; sort -n numbers   # sort, unique, numeric
uniq -c                  # count repeated adjacent lines (sort first)
cut -d: -f1 /etc/passwd  # field 1, ":" as separator
tr 'a-z' 'A-Z'           # translate characters
diff a.txt b.txt         # differences between two files
```

grep and regular expressions:

```bash
grep -i password file    # case-insensitive
grep -r "api_key" /var/www/   # recursive
grep -n / -v / -c / -l   # line numbers / invert / count / only file names
grep -E "^(root|admin):" /etc/passwd   # extended regex
grep -oE "[0-9]{1,3}(\.[0-9]{1,3}){3}" scan.txt | sort -u   # extract IPs
```

Regex basics: `^` start, `$` end, `.` any char, `*` zero or more, `+` one or more (`-E`), `[abc]` a set, `[^abc]` not in set, `\` escape.

Basic vs extended: plain `grep` uses basic regular expressions, where `+ ? | ( ) { }` are literal characters unless escaped (`\+`, `\|`). `grep -E` (extended) gives them their special meaning without backslashes.

Finding files:

```bash
find / -name "*.conf" 2>/dev/null          # by name, hide permission errors
find /home -type f -mmin -60               # files changed in the last hour
find / -size +100M 2>/dev/null             # bigger than 100 MB
find . -name "*.bak" -exec ls -l {} \;     # run a command on each result
locate passwd            # fast, uses a database (updatedb)
```

## 4. Pipes and redirection

```bash
cmd > out.txt            # stdout to file (overwrite)
cmd >> out.txt           # append
cmd 2> errors.txt        # stderr (file descriptor 2)
cmd > all.txt 2>&1       # both to the same file
cmd 2>/dev/null          # throw errors away
cmd < input.txt          # stdin from a file
cmd1 | cmd2              # stdout of cmd1 becomes stdin of cmd2
cmd | tee out.txt        # show on screen and save
```

Example: users with a login shell, sorted:

```bash
grep -vE "nologin|false" /etc/passwd | cut -d: -f1 | sort
```

## 5. Archives and compression

```bash
tar -cvf files.tar dir/          # create (c), verbose (v), file name (f)
tar -czvf files.tar.gz dir/      # + gzip (z); j = bzip2, J = xz
tar -tzvf files.tar.gz           # list contents (t)
tar -xzvf files.tar.gz -C /tmp   # extract (x) into /tmp
gzip file ; gunzip file.gz       # single files
bzip2 / bunzip2 ; xz / unxz
zip -r files.zip dir/ ; unzip files.zip
```

## 6. Basic scripting

```bash
#!/bin/bash
# ping-sweep.sh: which hosts in a /24 answer ping (lab networks only)
net=${1:?usage: $0 10.10.10}
for i in $(seq 1 254); do
    ping -c 1 -W 1 "$net.$i" > /dev/null && echo "$net.$i is up" &
done
wait
```

```bash
chmod +x ping-sweep.sh
./ping-sweep.sh 10.10.10
```

The pieces:

| Syntax | Meaning |
|---|---|
| `#!/bin/bash` | shebang: which interpreter runs the script |
| `$1 $2 ... $#  $@` | arguments, number of arguments, all of them |
| `$?` | exit code of the last command (0 = success) |
| `cmd1 && cmd2` | run cmd2 only if cmd1 succeeded; `\|\|` only if it failed |
| `if [ -f file ]; then ... fi` | test: `-f` file, `-d` directory, `-z` empty string, `-eq` numbers |
| `for x in list; do ... done` | loop over items |
| `while read line; do ... done < file` | loop over lines of a file |
| `exit 1` | stop the script with an error code |

### Editors (to write the scripts)

| Editor | Essentials |
|---|---|
| `nano` | type normally; `Ctrl+O` then Enter saves, `Ctrl+X` exits, `Ctrl+W` searches |
| `vi` / `vim` | starts in command mode: `i` to insert, `Esc` back to commands, `:w` save, `:q` quit, `:wq` save and quit, `:q!` quit without saving, `/word` search |

`vi` is worth knowing because it is on almost every Linux box, including minimal ones where nano is missing.

## 7. The system: hardware, processes, logs

```bash
uname -a                 # kernel version and architecture
cat /etc/os-release      # distribution and version
hostnamectl              # hostname, OS, kernel
lscpu ; free -h ; df -h  # CPU, memory, disk space
lsblk ; lsusb ; lspci    # block devices, USB, PCI
cat /proc/cpuinfo        # /proc: kernel info as files
dmesg | tail             # kernel messages (hardware, drivers)
uptime                   # how long it has been running, load average
lsmod                    # loaded kernel modules (drivers)
lsblk -f                 # disks, partitions and their filesystems
sudo fdisk -l            # partition tables (needs root)
```

Hardware in one paragraph: the CPU runs the code, RAM holds running programs (lost at power off), storage keeps data (HDD spinning disk, SSD/NVMe flash, faster). A disk is split into partitions, each with a filesystem (ext4, xfs, vfat for the EFI partition) mounted somewhere in the tree (`/`, `/boot`, `/home`). Drivers are kernel modules that let the kernel talk to a device; `/boot` holds the kernel itself.

Processes:

```bash
ps aux                   # every process; ps -ef is the same in another format
ps aux | grep nginx
top / htop               # live view; q to quit
kill 1234 ; kill -9 1234 # ask to stop / force
pkill -f "python3 -m http.server"
cmd &                    # run in background; jobs, fg, bg
nohup cmd &              # keep running after logout
```

Services and logs (systemd):

```bash
systemctl status ssh
sudo systemctl start|stop|restart|enable ssh
systemctl list-units --type=service --state=running
journalctl -u ssh --since "1 hour ago"
ls /var/log/             # auth.log, syslog, apache2/, nginx/ ...
```

Packages:

```bash
sudo apt update && sudo apt upgrade
apt search gobuster ; sudo apt install gobuster ; sudo apt remove gobuster
dpkg -l | grep ssh       # installed packages (Debian/Ubuntu); rpm -qa on Red Hat
```

## 8. Networking

```bash
ip a                     # interfaces and addresses (old: ifconfig)
ip r                     # routing table, default gateway (old: route -n)
ip neigh                 # ARP table: hosts this box has talked to
ss -tulpn                # listening TCP/UDP ports and their process (old: netstat -tulpn)
ss -tnp                  # established TCP connections
ping -c 3 10.10.10.5
traceroute 10.10.10.5
cat /etc/hosts           # local name -> IP overrides
cat /etc/resolv.conf     # DNS servers
host example.com ; dig example.com ; nslookup example.com
curl -I http://10.10.10.5/      # HTTP headers only
wget http://10.10.10.5/file.txt
nc -nv 10.10.10.5 80     # raw TCP connection (banner grabbing)
ip -6 a ; ping -6 ::1    # IPv6 addresses; ::1 is the IPv6 loopback (127.0.0.1 in IPv4)
host -t AAAA example.com # IPv6 address of a name
```

A socket is one end of a connection: IP address + port + protocol. That is what `ss` lists. IPv4 addresses are 32 bits (`192.168.1.10/24`), IPv6 addresses 128 bits (`fe80::1/64` is link-local, only valid on the local network).

## 9. Users, groups and permissions

Who am I and who else is here:

```bash
whoami ; id              # user, uid, gid, groups
who ; w ; last           # logged in now, what they do, login history
su - user                # switch user (needs that user's password)
sudo -l                  # what I may run as root (always check this on a target)
sudo cmd                 # run one command as root
```

Account files:

| File | Content |
|---|---|
| `/etc/passwd` | `name:x:uid:gid:comment:home:shell`, readable by all |
| `/etc/shadow` | password hashes, readable only by root |
| `/etc/group` | groups and their members |
| `/etc/sudoers` | who can use sudo (edit with `visudo`) |

uid 0 is root. System accounts usually have uid < 1000 and a `nologin` shell.

Managing users:

```bash
sudo useradd -m -s /bin/bash alice     # -m creates the home directory
sudo passwd alice
sudo usermod -aG sudo alice            # add to a group (-a = append, keep the others)
sudo groupadd analysts
sudo userdel -r alice                  # -r removes the home too
ls -a /etc/skel                        # template copied into every new home (.bashrc, .profile)
```

User types: root (uid 0, can do anything), standard users (uid 1000 and up on Debian/Ubuntu) and system users (low uids, no login shell) that exist only to run services such as `www-data` or `sshd`.

Permissions: `ls -l` shows `-rwxr-x---`: type, then owner / group / others.

| Letter | On a file | On a directory |
|---|---|---|
| `r` (4) | read | list names |
| `w` (2) | modify | create/delete files inside |
| `x` (1) | execute | enter (`cd`) |

```bash
chmod 750 script.sh      # owner rwx, group r-x, others ---
chmod u+x,o-r file       # symbolic form
chown alice:analysts file
chgrp analysts file
umask                    # default permissions mask (022 -> files 644, dirs 755)
```

Special permissions:

| Bit | Example | Effect |
|---|---|---|
| setuid (4) | `-rwsr-xr-x` | runs with the owner's rights (passwd is setuid root) |
| setgid (2) | `-rwxr-sr-x` | runs with the group's rights; on a dir, new files inherit the group |
| sticky (1) | `drwxrwxrwt` (`/tmp`) | only the owner can delete their files in that directory |

## 10. On a Linux target (host auditing)

The first five minutes after getting a shell on a lab machine. All read-only.

```bash
id ; hostname ; uname -a ; cat /etc/os-release
sudo -l                                  # allowed sudo commands
find / -perm -4000 -type f 2>/dev/null   # setuid binaries
find / -writable -type d 2>/dev/null | grep -v proc   # directories I can write to
cat /etc/crontab ; ls -la /etc/cron.*    # scheduled jobs
ss -tulpn                                # services listening only on localhost
ps aux                                   # what runs, and as which user
ip a ; ip r ; ip neigh                   # other networks? (pivoting)
ls -la /home/* ; cat ~/.bash_history     # users and their history
grep -ri "password" /var/www /opt /etc 2>/dev/null | head   # credentials in configs
```

Things that usually lead somewhere: a sudo rule on a program that can run commands, an unusual setuid binary, a cron job running a script I can write to, credentials in a web app's config file, a second network interface.

## 11. Linux and open source (theory part of Linux Essentials)

- **History**: Linus Torvalds released the Linux kernel in 1991; combined with the GNU tools it became a complete operating system. "Linux" is strictly the kernel, a distribution is kernel + tools + package manager + defaults.
- **Distributions**: Debian family (Debian, Ubuntu, Kali, Linux Mint; `.deb`, `dpkg`, `apt`), Red Hat family (RHEL, Fedora, Rocky, AlmaLinux; `.rpm`, `rpm`, `dnf`/`yum`), SUSE (openSUSE, SLES; `zypper`). Kali is Debian-based.
- **Embedded and cloud**: Android runs on the Linux kernel; Raspberry Pi OS is a Debian derivative for the Raspberry Pi; most cloud servers and containers run Linux.
- **Release cycles**: LTS releases (Ubuntu every two years, 5 years of standard support) for stability, regular releases for newer software; beta versions are for testing, stable versions for real use.
- **Choosing an OS**: Windows and macOS are proprietary, with one vendor deciding updates and hardware support; Linux is free to inspect and modify, with many distributions to choose from. Servers usually run Linux without a GUI and are managed over SSH.
- **Major open source applications**: LibreOffice (office), Firefox and Chromium (browsers), Thunderbird (email), GIMP and Inkscape (graphics), VLC (media); on servers Apache and nginx (web), MariaDB/MySQL and PostgreSQL (databases), Samba (Windows file sharing), NFS (Unix file sharing); languages such as C, Python, Java, JavaScript, PHP and shell.
- **Licences**: GPL is copyleft (if you distribute a modified version, it must stay GPL and come with its source); MIT, BSD and Apache are permissive (reuse allowed, even in closed software, keeping the notice). My repos use MIT.
- **FSF and OSI**: the Free Software Foundation defends software freedom (the four freedoms: run, study, share, modify); the Open Source Initiative approves open source licences and focuses on the development model. "FOSS"/"FLOSS" cover both.
- **Business models**: selling support and subscriptions (Red Hat), hosting the software as a service, dual licensing (free GPL version plus a paid commercial licence), paid extra features on top of an open core.
- **ICT skills and privacy**: use a password manager and a different password per site, turn on multi-factor authentication, keep the system updated; browsers store cookies and history (private mode does not hide traffic from the network, only from the local history); know where your data goes when you use cloud services.
