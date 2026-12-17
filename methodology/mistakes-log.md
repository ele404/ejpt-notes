# Mistakes log

Things I got wrong in labs, so I stop repeating them. This is the most useful file in the repository, and the most uncomfortable to keep. Add the specific mistake and the specific fix, not "be more careful".

Format: date, what happened, what I should have done.

---

- **(example)** Spent an hour on a web app before noticing port 2049 (NFS) was open and world-readable. → Finish the full service enumeration (step 3) before going deep on any one service.

- **(example)** Ran `nmap -sV -sC -p-` and waited twenty minutes. → Fast port scan first, then version and scripts on the open ports only.

- **(example)** Missed a service because it ran on a non-standard port and I only scanned the top 1000. → Scan all TCP ports on the first pass.

<!-- Add your own below. Keep them specific. -->
