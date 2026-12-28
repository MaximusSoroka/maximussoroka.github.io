# Website uptime check with a 60 second double check

A free n8n workflow. It checks one URL every 5 minutes and emails you when the site goes down, and again when it comes back up.

## What problem it solves

A single failed request is often not an outage. A deploy restart, a cold start or a short network blip between your n8n and the site can fail once and be fine a minute later. If the workflow emails on that first failure, you get alerts that turn out to be nothing.

So after a failed check this workflow waits 60 seconds and requests the URL again. It only treats the site as down if the second check fails too.

The second problem is repetition. A check that runs every 5 minutes and has no memory sends a new email on every run while the site stays down. This workflow keeps the last result (up or down) in workflow static data, so you get:

- one **down** email when the site changes from up to down
- no further emails while it stays down
- one **back up** email when it answers with HTTP 200 again

## How it is wired

1. **Every 5 minutes**: Schedule Trigger.
2. **Request website**: HTTP Request with a 10 second timeout.
3. **Status is not 200**: If. If the status is 200, the run goes straight to the state comparison.
4. **Wait 60 seconds**: only reached when the first check failed.
5. **Retry request website**: the same request again.
6. **Retry status is not 200**: If.
7. **Compare with last state**: Code node. Works out whether this run counts as up or down, compares it with the state saved from the last run, and decides: send the down email, send the back up email, or do nothing.
8. **Went down** and **Came back up**: If nodes that route to the right email.
9. **Send down alert** and **Send back up alert**: Send Email.

Both HTTP nodes use "full response", "never error" and `onError: continueRegularOutput`. That way a 4xx, a 5xx, a timeout or a DNS error becomes a status the If node can read, instead of stopping the workflow with an error.

A missing status (timeout or network error) counts as a failure, because the If condition is `{{ $json.statusCode ?? 0 }}` not equal to 200.

Only HTTP 200 counts as up. A redirect such as 301 counts as down, so point the check at the final address of the site, or change both If nodes to accept the codes you consider healthy.

## Import in 3 steps

1. Download `workflow.json`.
2. In n8n, open a new workflow, open the **…** menu and choose **Import from File**, then pick the JSON. You can also paste the JSON onto the canvas.
3. Configure the nodes below, then **Activate** the workflow. It ships inactive (`active: false`).

## What to configure

- **URL**: replace `https://example.com/` in **Request website** and in **Retry request website**. The URL also appears as text in both email nodes, so update it there too.
- **SMTP**: both email nodes use a placeholder credential named `SMTP account (placeholder)`. Create your own SMTP credential in n8n and select it in **Send down alert** and **Send back up alert**.
- **From and To**: change `monitor@example.com` and `alerts@example.com` to your addresses.
- **Interval**: default is every 5 minutes, set in **Every 5 minutes**.
- **Wait**: default is 60 seconds, set in **Wait 60 seconds** (Amount and Unit).

## Testing

Workflow static data is only saved for executions of an **active** workflow. A manual run with "Execute workflow" does not save it, so every manual run looks like the first run and a down site would alert every time.

To test properly:

1. Point both request nodes at a path you control that returns 404, and activate the workflow.
2. Wait for the first scheduled run. You should get one down email.
3. Wait for the next run. You should get no email.
4. Point both request nodes back at the real URL. The next run should send one back up email.
5. Leave it active.

## Use Slack, Telegram or another alert instead of email

Delete **Send down alert** and put a Slack, Telegram, Discord or other node in its place, connected from the true output of **Went down**. Do the same with **Send back up alert**, connected from the true output of **Came back up**. The new node can use the fields `firstStatus`, `secondStatus`, `previous` and `current` from **Compare with last state**.

## Limits

- It checks from one place. If your n8n host loses its own connection, both checks fail and you get a down email even if the site is fine.
- It does nothing while n8n is stopped, and it does not calculate uptime percentages.
- The 60 second wait delays a real alert by about a minute. It also keeps the execution open during the wait.
- One workflow checks one URL. Duplicate the workflow for more URLs, because the saved state belongs to the workflow.

## License

Free to use, change and share under the MIT license. No signup needed.

The file contains no credentials or secrets, only placeholders.
