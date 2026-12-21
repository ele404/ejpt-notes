# Service enumeration

Commands grouped by service, for the question "what can this port tell me without credentials?". The companion to [notes/03](../notes/03-enumeration.md) (the thinking) and [ports.md](ports.md) (what to check first). Lab targets only. `<t>` = target IP.

## SMB (139/445)

The richest service to enumerate. Try in this order.

```bash
# version, shares, OS, users
enum4linux -a <t>                         # broad, old but useful
nmap --script "smb-enum-*,smb-os-discovery,smb-security-mode" -p139,445 <t>

# list shares
smbclient -L //<t>/ -N                    # -N = no password (null session)
smbmap -H <t>                             # shows shares AND read/write access

# connect to a share and read it
smbclient //<t>/<share> -N
#   inside: ls, cd, get <file>, mget *, recurse ON, prompt OFF

# with credentials (found elsewhere)
smbmap -H <t> -u <user> -p <pass>
crackmapexec smb <t> -u <user> -p <pass> --shares   # also validates creds across hosts
```

Note the SMB version: SMBv1 points at known vulns (see [notes/06](../notes/06-system-host-based-attacks.md)).

## FTP (21)

```bash
nmap --script "ftp-anon,ftp-syst" -p21 <t>
ftp <t>            # try user "anonymous", any password; then ls, get, binary
```

## SNMP (161/UDP)

Leaks a huge amount if a community string is readable.

```bash
nmap -sU --script "snmp-info,snmp-interfaces,snmp-processes" -p161 <t>
onesixtyone <t> public          # guess the community string
snmpwalk -v2c -c public <t>      # dump the MIB (users, processes, software, ports)
```

## NFS (2049, via 111 rpcbind)

```bash
rpcinfo -p <t>
showmount -e <t>                 # exported shares; world-readable is a classic finding
sudo mount -t nfs <t>:/export /mnt/nfs -o nolock
```

## SMTP (25/465/587)

```bash
nmap --script "smtp-commands,smtp-enum-users" -p25 <t>
# manual user check (where in scope): connect and try VRFY / RCPT TO
nc <t> 25            # then: HELO x / VRFY root
```

## MySQL (3306) / MSSQL (1433) / PostgreSQL (5432)

```bash
nmap --script "mysql-info,mysql-empty-password" -p3306 <t>
mysql -h <t> -u root -p                      # default/weak creds where allowed
nmap --script "ms-sql-info,ms-sql-empty-password" -p1433 <t>
psql -h <t> -U postgres                       # default "trust" misconfig
```

## LDAP (389/636)

```bash
nmap --script "ldap-rootdse,ldap-search" -p389 <t>
ldapsearch -x -H ldap://<t> -s base          # anonymous bind, base DSE
```

## RPC / rpcbind (111)

```bash
rpcinfo -p <t>        # what RPC services are registered (points to NFS and others)
```

## Reminder

Anonymous / null / default access first, on every service. Write down every version and every username you find; they feed [vulnerability assessment](../notes/04-vulnerability-assessment.md) and the next host.
