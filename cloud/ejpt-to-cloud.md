# From eJPT to the cloud

The eJPT teaches penetration testing on classic networks: hosts, ports, services, shells. My goal is cloud, so this page maps each eJPT phase to its cloud-security counterpart on AWS. The methodology carries over; what changes is where the attack surface lives (identities and APIs instead of ports and hosts) and that everything is logged.

This is a study bridge, written for authorized testing only: my own accounts, lab accounts, or environments I have written permission to test. The cloud equivalents below are concepts and the names of the standard, documented controls, not a playbook against anyone's account.

## The one big shift

On a classic network you attack a host over a port. In the cloud the host still exists, but the softest surface is **identity**: who can call which API on which resource. A set of leaked keys is often worth more than a shell, because permissions, not network position, decide what you can reach. So the cloud version of "enumerate, find a weakness, use it" becomes "enumerate identities and permissions, find an over-permissive one, use it", and the whole time CloudTrail is recording.

## Phase by phase

| eJPT phase | Classic network | AWS counterpart |
|---|---|---|
| Information gathering | WHOIS, DNS, subdomains | public S3 buckets, exposed metadata, leaked keys in code/CI, Git history, certificate transparency for cloud hostnames |
| Scanning | nmap on ports | enumerating reachable services and their IAM-exposed APIs; `sts get-caller-identity` to learn who you are |
| Enumeration | SMB shares, service banners | enumerating what the current identity can do: attached policies, roles it can assume, readable buckets |
| Vulnerability assessment | version → CVE | over-permissive IAM policies, wildcards, missing conditions, public resources, no MFA |
| Exploitation | exploit a service → shell | assume an over-permissive role, read a secret, invoke a function as a privileged role |
| Privilege escalation | SUID / sudo / kernel | IAM privilege escalation: `iam:PassRole`, `iam:CreatePolicyVersion`, `lambda:CreateFunction` + pass a privileged role |
| Post-exploitation / pivoting | reuse creds, pivot subnets | reuse keys across services, assume roles across accounts, move through trust relationships |
| Auditing | Lynis against a baseline | config and posture review: IAM Access Analyzer, CloudTrail coverage, Config rules, CIS AWS benchmark |

## How my other projects fit this

The portfolio projects are the cloud versions of these phases (they live in their own repositories):

- **iam-paths** — the cloud equivalent of privilege-escalation enumeration: it maps who can become admin in an AWS account through IAM, the same "what can this identity reach" question as host privesc, applied to policies and trust relationships.
- **canarykeys** — detection, the defender's side of information gathering: decoy AWS keys that alert when someone uses leaked credentials, i.e. catching the first `get-caller-identity` an attacker makes.
- **aws-security-audit** — the cloud counterpart of the auditing module: automated posture checks against good practice, the Lynis idea moved to AWS.

(Those three repositories are part of the portfolio; this note names them rather than links them until they are public.)

## What to learn next, in this order

1. **IAM deeply**: policies, roles, trust, conditions, permission boundaries. In the cloud this is the whole game.
2. **Logging and detection**: CloudTrail, EventBridge, GuardDuty. Knowing what is recorded is both attacker caution and defender skill.
3. **One cloud-security benchmark**: the CIS AWS Foundations Benchmark gives a concrete checklist and a vocabulary.
4. **A cloud-pentest lab**: purpose-built vulnerable environments (for example CloudGoat, flaws.cloud) teach the IAM-centric attack paths safely, the way TryHackMe teaches the network ones.

## Why this matters for the eJPT itself

Nothing here replaces the eJPT syllabus. But the habit the exam trains, enumerate before you act and follow the evidence, is exactly the habit cloud security rewards. The eJPT is the foundation; this page is the direction I am taking it.
