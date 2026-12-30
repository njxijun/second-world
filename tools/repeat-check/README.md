# Repeat Check

How often does your scheduled AI see exactly the same input twice in a row? Check locally before changing your workflow.

**[Download Repeat Check (ZIP)](https://raw.githubusercontent.com/njxijun/second-world/main/tools/repeat-check/repeat-check.zip)** · [Inspect the HTML](repeat-check.html)

1. Unzip and open `repeat-check.html` in a desktop browser. No installation, account or API key. You can disconnect first.
2. Click **Run example**. The six fictional runs should show two repeats, one change, one alert and two baselines. The empty fifth file breaks the chain, so the sixth starts fresh.
3. Choose consecutive snapshots of one input, for example `001.csv`, `002.csv` and `003.csv`. Use a consistent prefix and a unique sequence number. Check the displayed order. The tool uses English numeric filename sorting, not modification dates.
4. Look for **Repeat** rows. You can download counts and the sequence of labels without filenames or contents. Click **Clear** to remove the list.

## How to read the result

A → A → B → A has **one** repeat. The last A follows B, so it counts as a change. A single space or timestamp also counts as a change. Files are compared as bytes, with no syntax or data-quality checks. Use 2–200 files of at most 5 MiB each. Review alerts separately.

The page does not upload files, call a model, or write browser storage. Opening the optional GitHub link takes you online. Keep private data out of public issues.

**Before changing a schedule**, verify the snapshot covers every input that matters, including deadlines and failed jobs. Compare against actual model calls. Identical bytes alone cannot tell you whether a call was unnecessary or what it cost.

## When timestamps hide useful signals

If a new export time masks an unchanged queue, try the [field-level example](../../samples/queue/README.md).

## Would a local check help?

Suppose your CSV refreshes every five minutes. Only the export time changes, but an unanswered ticket turns overdue at noon. A useful check would ignore the timestamp and still flag the deadline.

[Ask for a free fit check](https://github.com/njxijun/second-world/issues/new?title=Repeat%20Check%20fit%20question&body=Public%20issue.%20Use%20fictional%20details%20only.%20No%20logs%2C%20files%2C%20contact%20details%20or%20credentials.%0A%0AMy%20input%20%28JSON%20or%20CSV%29%20and%20how%20often%20it%20runs%3A%0AWhat%20stays%20the%20same%3A%0AWhat%20must%20trigger%20a%20review%2C%20even%20if%20the%20file%20is%20unchanged%3A%0A) with a made-up example like this one. The form opens a **public** GitHub issue. Never attach logs, files or contact details.

If you want a custom script for one workflow, [see the US$49 pilot and sample delivery](../../pilot.md).
