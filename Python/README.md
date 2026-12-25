# Python

## Count events with Counter

Run this example with Python 3 from the repository root. It uses only the standard library and reads the [sample log](../Notes/events.log.txt) one line at a time.

```python
from collections import Counter

counts = Counter()
with open("Notes/events.log.txt", encoding="utf-8") as log:
    for line in log:
        fields = line.split()
        if len(fields) == 2:
            counts[fields[1]] += 1

for event, count in sorted(counts.items()):
    print(count, event)
```

Expected output

```text
2 SAVE
1 START
1 STOP
```

The counter groups events as it reads them. Sorting here controls only the display order. Compare where sorting happens in [Bash](../Bash/).

[Try additional test cases](../Scripts/)
