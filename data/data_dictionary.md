# Data dictionary

All data is synthetic. Mentor approval: pending (applies to every file in data/).

## orders.csv (25 records)
| Column | Type | Meaning |
|---|---|---|
| order_id | text | Unique ID, ORD-1001 to ORD-1025 |
| customer_name | text | Placeholder name, not a real person |
| city | text | Delivery city |
| item | text | Product name |
| category | text | electronics, home, personal_care or clearance |
| quantity | integer | Units ordered |
| total_pkr | integer | Item total in PKR, excluding delivery fee |
| order_date | date (YYYY-MM-DD) | Date ordered |
| status | text | processing, shipped, delivered or cancelled |
| delivered_date | date or empty | Filled only when status is delivered |

## ticket_format.json (sample ticket)
| Field | Meaning |
|---|---|
| ticket_id | Unique ID, TKT-0001 style |
| order_id | Related order, or null |
| category | delivery, return, damaged_item, warranty or other |
| summary | One-line description |
| customer_message | What the customer said |
| priority | low, normal or high |
| status | draft or approved |
| requires_human_approval | Always true |
| approved_by | Staff name after approval, otherwise null |
| created_at | ISO 8601 time |

## policies/
Four Markdown files: delivery, returns, warranty, support. Each ## section is one citable unit.
