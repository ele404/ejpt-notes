# 11 - Social Engineering

Not named in INE's [March 2026 announcement](../exam-facts.md#what-changed-in-march-2026), so I treat it as background, not as a confirmed exam topic. Social engineering targets people instead of systems: convincing someone to hand over information or access they should not. For a junior tester this is awareness plus the basics of a controlled phishing exercise, run only with explicit authorization and a defined scope.

> Only ever against targets and people covered by a signed engagement. Phishing real people without written permission is illegal and harmful. Everything here assumes an authorized assessment with the client's knowledge, or a lab I own.

## Why it works

People want to be helpful, trust authority, and react to urgency. Social engineering exploits those reflexes: a convincing pretext bypasses technical controls because the human opens the door. In most real breaches, the first step is someone clicking or telling, not an exploit.

## The main techniques

- **Phishing**: mass deceptive messages (usually email) to harvest credentials or deliver a payload.
- **Spear phishing**: the same, tailored to a specific person using recon from [01](01-information-gathering.md).
- **Pretexting**: inventing a believable scenario and identity (IT support, a vendor, a colleague) to justify the request. The pretext is the story; everything else hangs off it.
- **Vishing / smishing**: the same over phone or SMS.
- **Baiting and tailgating**: physical variants (a dropped USB, following someone through a door).

## Pretexting, a bit deeper

A pretext needs three things to hold up: a plausible identity, a reason the target would expect this contact, and a request that fits the story. Recon makes it credible: names, roles, tools the company uses, ongoing projects. The more the message sounds like business as usual, the better it works, which is exactly why awareness training and verification procedures matter on the defensive side.

## Gophish, the lab tool

Gophish is an open-source framework for running authorized phishing campaigns and measuring them. The pieces:

- **Sending profile**: the mail server the campaign sends through.
- **Landing page**: the page the target lands on (often a cloned login) to capture what they submit.
- **Email template**: the message, with tracking.
- **Groups**: the recipients.
- **Campaign**: ties it together and reports opens, clicks and submitted data.

In a lab, I set all of this against my own mail server and my own test accounts. The point is to learn the workflow and produce the metrics a real awareness assessment reports, not to deceive anyone outside the exercise.

## The defender's side

Knowing the attack is how you teach people to resist it: verify unexpected requests through a second channel, distrust urgency, check sender addresses and links, report rather than click. A phishing assessment's real deliverable is better-trained people and better processes, not a list of who failed.

## Practice

- Gophish in my own lab, sending to test mailboxes I control.
- TryHackMe *Phishing* module and the *Social Engineering* rooms.

## Reminders

- Written authorization and a clear scope, always. No exceptions.
- Recon makes the pretext; a generic message fails.
- The goal of an authorized exercise is awareness and metrics, handled respectfully.
