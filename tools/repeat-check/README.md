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

If a new export time masks an unchanged queue, try the [field-level example](../../samples/queue/README.md). For one custom JSON or CSV check, [see the US$49 pilot and free fit check](../../pilot.md). Describe only a fictional workflow and one change you must catch.
