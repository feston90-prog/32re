# Lead tracker

`lead-tracker.xlsx` keeps track of every brand you contact, from the first email to the first order. It works in Excel on Windows and in the Excel app on your phone (OneDrive).

## The sheets
- **How to use**: these same instructions, inside the file.
- **Leads**: one row per brand. Stage, Source, Priority and Country have dropdown lists. The **Follow-up due** column says **DUE** (and the row turns orange) when the Next action date is today or earlier.
- **Summary**: counts brands per stage and per country, and compares your numbers with the quarterly targets (100–120 contacted, 15–20 conversations, 5–8 quote requests, 2–3 samples, 1–2 new customers). Change the yellow cells (quarter start date, targets) when you need to.
- **Lists**: the values behind the dropdowns.

## 5 minutes a day
1. Open **Leads**. Filter the **Follow-up due** column on **DUE** (or just look for orange rows).
2. Do the action: send the follow-up, call, send the quote.
3. Update the row: **Stage**, **Last contact date** (today), **Next action** and **Next action date**.
4. After every reply, move the **Stage** forward straight away. No reply after follow-up 2: set **Later** or **Not interested**.
5. Once a week, look at **Summary**.

Typical timing: first contact → follow-up 1 after 5–7 days → follow-up 2 after about 2 weeks.

## Stages
Target · First contact sent · Follow-up 1 sent · Follow-up 2 sent · Replied / call · Drawing / quote request · Quote sent · Sample ordered · First order · Later · Not interested

## Example rows
The 5 rows whose Brand starts with **EXAMPLE** are made-up brands. They show how to fill in a row and are **not** counted on the Summary. Delete them when you like.

## Importing the target list
The column names match `marketing/1-target-list/target-list.csv`: **Brand, Country, City, Website, Role to contact, Priority**. Open the CSV, copy each of those columns and paste it into the column with the same name in **Leads** (Paste → Values). Then set Source = *Target list* and Stage = *Target* (or ask Claude to do the import).
