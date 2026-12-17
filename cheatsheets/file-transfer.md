# File transfer quick reference

Moving tools onto a target and loot off it. Know several methods, because any given host blocks some. Concepts, not copy-paste exploits.

## Direction and method

| Situation | Typical method |
|---|---|
| Target can reach me over HTTP | Serve a folder on my box, download from the target |
| Windows target | SMB share on my box is often the smoothest |
| SSH available | SCP/SFTP in either direction |
| Locked-down target | Built-in tools: `wget`, `curl`, `certutil` (Windows), PowerShell |

## Notes to self

- Start a web server on the attacker side only while you need it, then stop it. Note the port.
- On Windows, `certutil` and PowerShell downloads work when nothing else is installed.
- Check what the target actually has: not every box has `wget` *and* `curl`.
- Record which method worked, because you will transfer again later and want the one that already got through.
- Think about what is noisy and what the exam or engagement rules allow.

## After transfer

- Verify the file arrived intact (size, or a checksum if it matters).
- Make it executable if needed, run it from a writable location.
- Clean up what you drop, and note where you put things so you can remove them.
