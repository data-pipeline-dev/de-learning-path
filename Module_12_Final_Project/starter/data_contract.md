# Orders data contract

## orders.csv

| Column | Type | Required | Rule |
|---|---|---:|---|
| order_id | integer | yes | Unique business key |
| customer_id | string | yes | Must exist in customers.csv |
| amount | decimal(12,2) | yes | Numeric and greater than zero |
| status | string | yes | paid, pending, or failed |
| created_at | timestamp | yes | Valid timestamp |

## customers.csv

| Column | Type | Required | Rule |
|---|---|---:|---|
| customer_id | string | yes | Unique business key |
| customer_name | string | yes | Non-empty |
| city | string | yes | Non-empty |

## Acceptance rules

- Keep source files immutable.
- Reject a row if order_id is missing/duplicated, customer_id is missing/unknown, amount is non-numeric/non-positive, status is outside the allowed list, or created_at cannot be parsed.
- Preserve all rejection reasons.
- For the provided data: received=8, accepted=6, rejected=2, accepted amount=3990.00.
