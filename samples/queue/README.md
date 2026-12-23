# Five exports, two changes worth reviewing

This example starts with one open ticket. The old rule sends every readable export for review. The local check compares ticket IDs and statuses first.

| Run | Fictional input | Before | With the local check |
|---|---|---|---|
| 1 | Export time changes | Review | Skip |
| 2 | Ticket 17 becomes blocked | Review | Review 17 |
| 3 | Same file again | Review | Skip |
| 4 | Broken JSON | Alert | Alert, keep last good state |
| 5 | File restored with ticket 18 | Review | Report recovery and review 18 |

**Result:** Four review requests become two. Both relevant changes are detected. The test made zero model calls. No customer data, production savings or billing estimates are involved.

[Download the offline report and Python script](https://raw.githubusercontent.com/njxijun/second-world/main/samples/queue/Pilot-Sample.zip) or [inspect the code](queue_replay.py). Unzip, open Pilot-Sample.html in a browser, then run the following from the extracted folder with Python 3.8 or later.

```sh
python3 -I queue_replay.py
```

Expect four tests to pass. The other tests cover repeated failure and recovery, deletion, and duplicate IDs. State is held in memory during the replay. A production check needs durable state and a list of all fields that matter to your workflow.

[Back to the US$49 pilot](../../pilot.md)
