![Gasim Naghiyev — Cybersecurity Student at Vilnius University](assets/gasim-naghiyev.png)

# Cybersecurity Journey

I study Information Systems and Cyber Security at Vilnius University. Here I document Linux labs and build small tools in Python and Bash to understand what system logs can tell us.

[Featured project](#session-timeline) · [Published work](#published-work) · [Practice](#practice-with-a-sample-log) · [Study roadmap](#study-roadmap)

## Session timeline

A Python command-line tool that reconstructs sessions from a fictional event log and flags inconsistent records. It produces Markdown or JSON and uses only the standard library.

**Four starts, two complete sessions.** In the [sample log](Scripts/timeline/example.txt), one start repeats and another has no matching stop. The two complete sessions account for **9 minutes**.

[Read the report](Scripts/timeline/report.md) · [Explore the code](Scripts/timeline/timeline.py) · [Inspect the tests](Scripts/timeline/test_timeline.py)

<details>
<summary>Run the example and tests locally</summary>

From the repository root with Python 3.9 or newer, run

```sh
python3 Scripts/timeline/timeline.py Scripts/timeline/example.txt
python3 -m unittest discover -s Scripts/timeline -v
```

[Input format and limitations](Scripts/timeline/)

</details>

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
