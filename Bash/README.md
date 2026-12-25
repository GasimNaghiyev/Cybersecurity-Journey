# Bash

## Count events in a text file

Run this pipeline from the repository root using the [sample log](../Notes/events.log.txt).

```bash
awk 'NF == 2 {print $2}' Notes/events.log.txt | LC_ALL=C sort | uniq -c
```

The first command selects the event name from each two-field row. Sorting puts identical names together so that `uniq -c` counts them in one group.

| Event | Count |
| --- | ---: |
| SAVE | 2 |
| START | 1 |
| STOP | 1 |

Try moving one SAVE row below STOP in a copy of the file. What changes if you omit the sort step?

[Compare the Python version](../Python/) · [Test cases](../Scripts/)
