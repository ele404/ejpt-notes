# Shells and pivoting quick reference

Concepts for turning access into a usable shell and reaching further into a network. High level on purpose: read the specifics in the training material, and only ever against authorized targets.

## Getting a usable shell

- A first shell is often fragile: no tab-completion, no job control, dies on Ctrl-C.
- Stabilising it (upgrading to a proper interactive TTY) makes everything after easier. Learn the standard way to do this on Linux; it is a few steps you want memorised.
- Note the difference between a bind shell (you connect to the target) and a reverse shell (the target connects back to you). Reverse shells are the default when the target is behind a firewall that blocks inbound but allows outbound.

## Listeners

- A listener on the attacker side catches a reverse connection. Note the port, and match it to what the payload expects (LPORT).
- Keep track of which session is which when you have several.

## Pivoting (the exam's favourite twist)

<img src="../assets/pivoting.svg" alt="Pivoting through a compromised host" width="520">

The idea: some targets are only reachable through a machine you already control.

1. You compromise host A, which sits on your network and on an internal network.
2. You enumerate A and find it has a second interface or a route to 10.x you could not reach before.
3. You route traffic through A: either a proxy you run through your session, or a route added through the framework's session.
4. From there you scan and attack the internal network as if you were local to it.

Mental checklist on every new host:
- What interfaces and routes does it have? (`ip`, `ipconfig`)
- What hosts does it know about? (ARP table, hosts file, known_hosts)
- Can it reach a network I could not?

If yes, that internal network is a fresh step 1: discover, scan, enumerate, all over again, now from inside.

## Keep notes

- Which host is the pivot, which port the proxy is on, which credentials opened what.
- Draw the network as you learn it: boxes and arrows beat a wall of IPs. (A whiteboard-style diagram is worth the two minutes.)
