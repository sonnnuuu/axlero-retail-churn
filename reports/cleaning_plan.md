# Cleaning Plan: Online Retail II

Project: Axlero Retail Churn (Customer Segmentation and Churn Prediction)

## Data

- Source: Online Retail II dataset, loaded into PostgreSQL (table `online_retail_raw`).
- Total rows: 1,067,371.
- Raw file is kept untouched in `data/raw/`. Cleaned data is saved in `data/interim/`.

## What was found

| Check | Result |
| --- | --- |
| Rows with no customer_id | 243,007 (22.77% of rows, 15.40% of revenue) |
| Cancelled orders (invoice starts with C) | 19,494 |
| Rows with quantity <= 0 or price <= 0 | 25,700 |
| Rows dropped in total | 25,702 (2.41%), including 1 outlier row |
| Revenue from the United Kingdom | 85.2% |

## Decisions

1. **Cancelled orders and rows with quantity <= 0 or price <= 0 are dropped.**
   They are returns and data errors, not real sales. This removes 2.41% of the data, which is below Axlero's 5% limit.
2. **Rows with no customer_id are kept and flagged (`is_guest`).**
   A customer id cannot be guessed, and these rows are 22.77% of the data, so deleting them would break the 5% limit. They stay in sales analysis. They are left out only from customer-level RFM, because RFM needs to know the customer.
3. **Non-product items are excluded from product rankings.**
   `POSTAGE`, `DOTCOM POSTAGE` and `Manual` are shipping charges or manual entries, not products.
4. **One extreme order is removed as an outlier.**
   Invoice 581483 contained 80,995 units of PAPER CRAFT , LITTLE BIRDIE (revenue 168,469.60, dated 2011-12-09). It was cancelled 12 minutes later by invoice C581484 with the same quantity, so it was not a real sale. It is removed from sales analysis (1 extra row).
5. **December 2011 is an incomplete month.**
   The data ends on 2011-12-09, so the monthly revenue bar for December 2011 is low only because the month is not complete.

## Rule for future steps

- No step may drop more than 5% of all rows in total.
- Every cleaning step is written in code (notebook or `src/`) so it can be repeated, and the numbers are reported in the notebook.
