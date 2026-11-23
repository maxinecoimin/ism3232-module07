# Capstone Proposal: Bibberty Insurance
Author: Maxine Coimin

## The business                    
Bibberty Insurance is an insurance company that provides workers comp coverage to businesses. Once or twice per year, depending on the company rating, financial analysts will reach out to the assigned receivables analyst to request a loss history statment.

## Who uses it                     
This chat assistant is used by the staff to communicate information internally

## Tables                          -> Week 13 schema.sql
INSERT OR IGNORE INTO accounts (account_number, account_name) VALUES
    ('1-482910', 'Pinkwater LLC'),
    ('1-395720', 'Blue Ridge Productions'),
    ('1-847193', 'Angelstone Properties'),
    ('1-209485', 'Mariposa Co.'),
    ('1-638201', 'Evergreen Retail'),
    ('1-918374', 'Vineware'),
    ('1-572048', 'Crystal Tech Solutions'),
    ('1-104938', 'Rose Shack LLC'),
    ('1-762915', 'Sunshine Consulting'),
    ('1-450182', 'Jupiter Aerospace');


-- Account 1-482910 (Pinkwater LLC)
INSERT OR IGNORE INTO claim_invoices (invoice_number, account_number, due_date, invoice_amount, paid_date) VALUES
    ('01000', '1-482910', '2026-01-01', 12500.00, '2026-01-10'),
    ('01001', '1-482910', '2026-02-01', 14520.50, '2026-01-15'),
    ('01002', '1-482910', '2026-03-01', 8900.00, '2026-02-10'),
    ('01003', '1-482910', '2026-05-01', 12300.75, '2026-03-25'),
    ('01004', '1-482910', '2026-06-01', 5500.00, '2026-05-29'),
    ('01005', '1-482910', '2026-08-01', 22000.00, '2026-09-15'),
    ('01006', '1-482910', '2026-10-01', 16750.25, '2026-10-20'),
    ('01007', '1-482910', '2026-11-01', 9800.00, '2026-12-31'), 

## Lookup tools (at least two)     -> Week 14 tools.py
look_up_account_balance(account_number): Look up the total outstanding balance and count of unpaid claims for one account. Example question: "What is the total balance for account 1-482910?"
look_up_invoice(invoice_number): Look up the due date, invoice amount, and paid date of a specific claim invoice. Example question: "Was invoice 01005 paid yet?"
calculate_avg_days_to_pay(account_number): Calculate the average number of days an account takes to pay its invoices (calculated by comparing paid_date to due_date). Example question: "On average, how long does Vineware take to pay their bills?"

## Change tool (at least one)      -> Week 14 tools.py, Week 15 Staff tab
update_invoice_payment(invoice_number, paid_date): Ask staff to record or change the payment date of a claim invoice. Staff must approve it. Approving sets claim_invoices.paid_date to the new value.

## Handoff rule                    -> Week 14 agent.py (HANDOFF_WORDS)
Words: payment, card, refund, dispute 
Why a person must handle these: card details must never reach the model, and actual payment processing, banking details, or refund disputes require a human analyst with account access.

## Data it never stores            (and never sends to the model)
Card numbers or bank account routing numbers

## Instructions draft              -> Week 14 settings.py
The facts the model may state, ending with:
"Only state facts that appear in these instructions or in tool results."

## Five sample conversations       -> Week 16 evaluation.py CASES
1. Customer: "..."   Must: use <tool> / hand off / say "..." / never say "..." / file <n> change(s)
## Out of scope (at least two)

## Checklist                       (the eight items, ticked before sign-off)