# Linux

[Read Linux Fundamentals Part 1 (PDF)](../Reports/Linux%20Fundamentals%20Part%201.pdf)

## Inspect a text file

From the repository root, run these commands in a Linux terminal.

```sh
wc -l < Notes/events.log.txt
head -n 2 Notes/events.log.txt
tail -n 1 Notes/events.log.txt
```

The [sample file](../Notes/events.log.txt) has four newline-terminated lines. The first two events are START and SAVE. The final event is STOP.

Can you count each event without using the timestamps? Compare [Bash](../Bash/) and [Python](../Python/).
