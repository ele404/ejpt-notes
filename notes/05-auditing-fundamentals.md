# 05 - Auditing Fundamentals

A security audit checks whether an organisation's security controls are effective and whether it complies with the policies, standards and regulations it has to follow. It is broader and more procedural than a pentest. The eJPT includes it because a junior tester has to understand where a pentest sits inside that bigger picture, and how to frame findings for people who think in terms of compliance.

## Audit, assessment, pentest: not the same thing

| | Security audit | Penetration test |
|---|---|---|
| Purpose | Is the overall posture effective and compliant? | Can a real attacker break in, and how far? |
| Scope | Wide: policies, procedures, technical controls, physical security | Narrow: specific systems, networks or apps |
| Method | Documents, interviews, configuration reviews, compliance checks | Tools and techniques to breach and exploit |
| Outcome | Gaps in policy and controls, compliance status | Concrete vulnerabilities and attack paths |
| Frequency | Regular (often yearly) or as regulation requires | As needed: after changes, on a schedule, for compliance |

A vulnerability assessment sits between them: it finds and ranks weaknesses but stops short of exploiting them.

## The audit lifecycle

1. **Planning and preparation**: objectives, scope, documentation, team, schedule.
2. **Information gathering**: read the policies, interview staff, collect configs and network diagrams.
3. **Risk assessment**: list assets and threats, evaluate weaknesses, assign risk by likelihood and impact.
4. **Execution**: technical testing (scans, config reviews, sometimes a pentest), compliance checks, control evaluation.
5. **Analysis**: compare against standards, prioritise findings.
6. **Reporting**: findings, non-compliance, recommendations.
7. **Remediation and follow-up**: fix, then re-audit to confirm.

## How audits and pentests connect

- **Sequential**: audit first to find policy and control gaps, then a pentest to check whether the technical fixes actually work. Common in regulated businesses.
- **Combined**: one engagement covering both, which is more efficient and gives a single picture.

The practical lesson: when a client has a compliance requirement, your pentest scope and your report should speak to it. A finding framed as "this breaks requirement X of standard Y" lands harder than the same finding without context.

## GRC

Governance, Risk and Compliance: how an organisation sets its security rules (governance), decides which risks matter (risk), and proves it follows the law and standards (compliance). Knowing GRC makes your recommendations fit the client's framework instead of floating free.

## Frameworks, standards, guidelines

- **Frameworks** give structure, flexible: **NIST CSF** (Identify, Protect, Detect, Respond, Recover), **COBIT** (IT governance).
- **Standards** set requirements you must meet: **ISO/IEC 27001** (information security management), **PCI DSS** (payment card data), **HIPAA** (US health data), **GDPR** (EU personal data).
- **Guidelines** are recommended practice: **CIS Controls**, **NIST SP 800-53** (a catalogue of security controls).

For me, GDPR is the one that matters most day to day, being in the EU.

## Hands-on: auditing a Linux server with Lynis

Lynis is an open-source auditing tool for Unix systems. It checks configuration against good practice and produces a hardening score and a list of suggestions.

```bash
sudo apt install lynis
sudo lynis audit system        # full local audit; read the warnings and suggestions at the end
```

The workflow the course follows: write a baseline security policy, audit the server against it with Lynis, remediate what it finds, then run a pentest to confirm the remediation held. This lines up with my own [ansible-ubuntu-hardening](https://github.com/ele404/ansible-ubuntu-hardening) project, which applies a hardening baseline as code.

## Practice

- *Lynis* on a VM I own (my own lab, not a target): audit, fix, re-audit, compare scores.
- TryHackMe *Security Principles* and *Governance & Regulation* rooms for the GRC vocabulary.

## Reminders

- Know which standard a client cares about before scoping.
- Frame findings in compliance terms when it applies.
- A pentest validates controls; an audit checks whether the controls exist and are followed.
