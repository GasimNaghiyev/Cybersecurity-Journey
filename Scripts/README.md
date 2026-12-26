# Scripts

[Session timeline](timeline/) reconstructs sessions and flags inconsistent events. [View the example report](timeline/report.md).

## Event counting practice

Use these checks when turning the [Bash](../Bash/) or [Python](../Python/) example into a standalone script. Start each test with a fresh copy of the [sample log](../Notes/events.log.txt) and point the example at that copy.

| Change to the input | Expected result |
| --- | --- |
| No change | SAVE × 2, START × 1, STOP × 1 |
| Move the first SAVE row to the end | Same counts |
| Add a blank line and a one-word line | Same counts |
| Add `09:05 SAVE` | SAVE increases to 3 |
| Use an empty file | No event rows |

Both examples check the number of fields only. Predict what happens with `unknown SAVE` and record your reasoning in a [study note](../Notes/).
