# Cybersecurity Learning Journey

I'm Gasim, a Cyber Security student at Vilnius University. I use this repository to document my lab work, keep study notes and practise explaining what I learn.

## Featured project · Session timeline

**Can you trust a session count based on START events alone?** The [sample log](Scripts/timeline/example.txt) contains four starts. One repeats while a session is open and one never closes. Only two sessions contribute to the measured **9 minutes**.

[Read the report](Scripts/timeline/report.md) · [Run the Python tool](Scripts/timeline/) · [Inspect the tests](Scripts/timeline/test_timeline.py)

```sh
python3 Scripts/timeline/timeline.py Scripts/timeline/example.txt
```

## Published work

| Title | Collection | Format |
| --- | --- | --- |
| [Linux Fundamentals Part 1](Reports/Linux%20Fundamentals%20Part%201.pdf) | [Reports](Reports/) | PDF |
| RootMe | [TryHackMe](TryHackMe/) | Lab write-up |

Browse the [CTF write-ups](CTF-Writeups/) for the same work grouped by activity.

## Practice with a sample log

How many times did each event occur? Start with [four fictional log entries](Notes/events.log.txt). Follow the [Linux exercise](Linux/) to inspect the file, then compare the [Bash](Bash/) and [Python](Python/) solutions. The [scripts guide](Scripts/) lists cases to test when you adapt either solution.

## Study roadmap

| Area | Study prompts |
| --- | --- |
| Network traffic | [Networking](Networking/) · [Wireshark](Wireshark/) |
| Application security | [Web security](Web-Security/) · [Cryptography](Cryptography/) |
| Lab journal | [TryHackMe](TryHackMe/) · [Hack The Box](HackTheBox/) |

My goals are to build practical skills, document progress and share reusable notes and scripts. I keep a [study note template](Notes/) for recording observations and open questions.
