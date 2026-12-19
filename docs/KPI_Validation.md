# Dashboard audit and KPI definitions

The original screenshot and Power BI report remain available. This note documents a review of the screenshot and supplies proposed corrections. It does not claim that the live report was edited or that the workbook has been reconciled.

## Findings from the existing screenshot

| Preview label | Display | Recommended correction |
| --- | --- | --- |
| Total Transactions | 300K | Validate at transaction-ID grain and display a whole number. |
| Total Value | ₹3.47bn | Document whether all statuses or only successful payments are included. |
| Unique Users | 96.00% | Use a distinct count of nonblank user IDs, formatted as a whole number. |
| Successful Rate | 108K | Use successful transactions divided by total transactions, formatted as a percentage. Alternatively label a count as Successful Transactions. |
| MoM Growth (two cards) | 117.30% on both | Calculate separate month-over-month measures for transaction count and value; specify the selected month and previous month. |
| Weekday / weekend | 71.53% / 28.47% | These are shares of activity, not average daily volumes. Compare transactions per weekday vs per weekend day before claiming stronger daily usage. |

The numbers above are transcribed from the screenshot, not independently validated results. No new business results are asserted.

## Reproduce the data-quality audit locally

Download the original Excel workbook from the repository root. Its size prevents GitHub from rendering a preview. The audit script reads the workbook without modifying it or printing user IDs.

```bash
python -m pip install -r requirements-audit.txt
python tools/audit_workbook.py Phonepe-Final-Dataset.xlsx --inspect
```

Use the actual worksheet name and exact first-row headers shown by inspection. The script expects a transaction-level sheet with a single header row and no subtotal or footer records. Example invocation using illustrative (not verified) column names:

```bash
python tools/audit_workbook.py Phonepe-Final-Dataset.xlsx \
  --sheet "Transactions" --transaction-id "TransactionID" \
  --user-id "UserID" --amount "Amount" --status "Status" --date "Date"
```

The output reports row counts, distinct transaction and user IDs, duplicate transaction-ID rows, status distribution, successful-row rate, missing values, invalid/negative amounts and monthly row counts. Review duplicate IDs, missing statuses and invalid values before using row-level totals as transaction-level KPIs. Excel-native dates and ISO date strings are supported; if the sheet stores another date format, standardize it first in Power Query. Pass repeated `--success` flags if the workbook uses different status names.

Run the automated test using a small synthetic workbook:

```bash
python -m unittest discover -s tests -v
```

## Proposed Power BI measures

Map the workbook's actual column names to the illustrative names below: Transaction ID, User ID, Amount, Status, Date. Set Amount to decimal/currency and Date to date in Power Query. Standardize status spellings, including "Successfull", to "Successful". Validate that each transaction ID represents one event before comparing sums to distinct counts.

Create a contiguous Calendar table, relate Calendar[Date] to Transactions[Date], mark it as a date table, and sort month labels by a year-month key.

```dax
Total Transactions =
DISTINCTCOUNTNOBLANK(Transactions[Transaction ID])

Total Value =
SUM(Transactions[Amount])

Unique Users =
DISTINCTCOUNTNOBLANK(Transactions[User ID])

Successful Transactions =
CALCULATE(
    [Total Transactions],
    REMOVEFILTERS(Transactions[Status]),
    Transactions[Status] = "Successful"
)

Successful Rate =
DIVIDE(
    [Successful Transactions],
    CALCULATE([Total Transactions], REMOVEFILTERS(Transactions[Status]))
)

Average Transaction Value =
DIVIDE([Total Value], [Total Transactions])

Previous Month Transactions =
CALCULATE([Total Transactions], DATEADD('Calendar'[Date], -1, MONTH))

Transaction MoM Growth =
VAR PreviousMonth = [Previous Month Transactions]
RETURN DIVIDE([Total Transactions] - PreviousMonth, PreviousMonth)

Previous Month Value =
CALCULATE([Total Value], DATEADD('Calendar'[Date], -1, MONTH))

Value MoM Growth =
VAR PreviousMonth = [Previous Month Value]
RETURN DIVIDE([Total Value] - PreviousMonth, PreviousMonth)
```

Format count measures as whole numbers, Value as INR currency, and rates/growth as percentages. The success-rate example intentionally ignores the status slicer while respecting other filters. Document that behavior in a tooltip. The MoM examples are intended for a single month context; use a month-specific card selection or a latest complete month measure instead of showing an ambiguous all-year comparison.

Before publishing the updated report, independently reconcile all-status counts and amounts against the audit output using the same date range and filters. A dashboard screenshot is not a substitute for this reconciliation. Keep the original workbook private if it contains real customer data; never publish individual transaction or user records without authorization.
