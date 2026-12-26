# Sales Follow-Up Queue

Turn a CSV export into a daily call list, oldest deadlines first. Everything runs locally. The tool sends no messages and needs no API keys or third-party libraries.

## Quick start

Install Python 3.11 or newer. Open a terminal in the extracted folder. On Windows run

```powershell
py followup.py sample.csv --today 2026-12-26
py -m unittest -v
```

On macOS or Linux use python3 in place of py. The sample should show Demo Studio three days overdue and Demo Bakery due today.

## Your own leads

Keep private records outside this repository. Copy sample.csv to a private directory and replace the fictional rows. Use the columns name, status and follow_up. Enter dates as YYYY-MM-DD. Valid statuses are open, won, lost and opted_out. Only open leads due today or earlier appear. Omit --today to use your computer's local date.

```powershell
py followup.py "C:\Private\leads.csv"
```

Review consent before contacting anyone. The tool relies on the status you supply and cannot check for opt-outs elsewhere.

## Contributing

Reproduce bugs with fictional data and include a regression test with fixes. Never include customer records in issues or pull requests.
