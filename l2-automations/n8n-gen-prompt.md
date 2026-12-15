This is the workflow I want to build:

```
Read the incoming emails. Spam or phishing emails are ignored. Requests of support are answered with an agent, request of refund under 50 CHF are automatically executed, otherwise they are inserted in the system waiting for human approval. Lastly, potential lead emails are sent to our sales representative.
````

## Implementation details:

Trigger: email gmail every minute (we are a local installation with no reachable webhook)

For every email:

1. go through a decision model (http block already configured, just update the possible decisions with SPAM, PHISHING, SUPPORT, REFUND, SALES)

2. switch:

    - SPAM, PHISING are recorded on google sheet tab "IGNORED", columns "from" and ""
