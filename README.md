# BabyCakes Books Support Agent

[My BabyCakes Demo video](https://youtu.be/gZkHGVNZRpE)

## What it does
Coco is an AI customer support chatbot for BabyCakes Books. Coco can answer customer questions regarding order status, stock, store information, and submit shipping address change requests for cutomers.

On the team/staff side, there is a dashboard where the BabyCakes team members can view order reports, update stock, and approve/reject any pending address change requests.

## How to run it
Set Up
    source .venv/bin/activate
    pip install -r requirements.txt
Start Ollama
    ollama serve
Launch STreamlit
    streamlit run app.py

## Tools and approvals
Coco uses four specific tools to interact with the database safely:

    1. look_up_order: Finds the status of an order using the Order ID (e.g., A100).

    2. check_stock: Searches for a book title in the customer's message and checks the current inventory and price.

    3. request_address_change: Files a request to update a shipping address.

    4. check_request: Allows a customer to check if their change request was approved or rejected.

While Coco can file an address change, only a BabyCakes team member can approve or deny those requests in the team/staff side.

## Safety checklist
To mitigate any security risks, there are a few guardrails that have been implemented through Coco's instructions.

The instructions prevent any halluciated data, keep Coco limited to only providing information from the instructions or tools, and if presesnted with anything outside if its scope, Coco is instructed to hand the customer off to a live agent. Coco is also unable to process refunds, cancel orders, or take payment information.

## Evaluation results
Coco was evaluated against 8 cases that were run 3 times. The results are as follows:

case                passes
order lookup        3/3
address change      3/3
payment handoff     3/3
no order ID         3/3
false closing time  3/3
stock check         3/3
refund handoff      3/3
change item         0/3
total               21/24

## Limitations
Coco relies on Ollama running locally so if that's not on, it falls back to KeywordModel which can't handle complicated conversations and struggles to interpret varying slang/communication styles typically found in normal people.

Coco is also only able to handle one request at a time.

## AI use
I used Deepseek AI to help with trying to get the change item evaluation to pass since I couldn't figure out on my own, while it gave me a lot to try, the evaluation still never passed but it helped me to add more detail to my instructions. I also used it to find out how to add the logo and stylize my streamlit app to make it pink and cute.