# Weekly new UK visa sponsors: n8n workflow + MCP config

Template for the Apify Actor [`viktorov_aa/uk-visa-sponsor-register`](https://apify.com/viktorov_aa/uk-visa-sponsor-register?utm_source=github&utm_medium=template&utm_campaign=uk-visa-sponsor-register).
It runs the Actor once a week in `changes` mode and lists the sponsoring organisations that were **added** to the Home Office register of licensed sponsors (Worker and Temporary Worker routes) since the previous run.

Files:

| File | What it is |
| --- | --- |
| `n8n-workflow.json` | n8n workflow to import (Schedule Trigger -> Actor input -> HTTP Request to the Apify API -> keep added sponsors -> build a message) |
| `mcp-config.json` | MCP client config that exposes this Actor through the Apify MCP server |
| `sample-output.json` | Real `added` rows from a comparison of the registers of 2026-12-11 and 2026-12-15 |
| `sample-message.txt` | What the "Build message" node produces from those rows |

No tokens are stored in these files.

## How it works

1. **Every Monday 08:00** (schedule trigger; change the day or time as you like).
2. **Actor input** builds `{"mode": "changes", "maxRows": 5000, "saveSnapshot": true}`.
   - `mode: changes` returns one row per change since the snapshot saved by the previous run, with `changeType` = `added`, `removed`, `rating_downgraded`, `rating_upgraded`, `licence_changed` or `routes_changed`.
   - `maxRows` is set high on purpose. The default is 25, and changes are delivered in the order removed, downgraded, added, other, so a low cap can cut off the `added` rows. You pay only for rows actually stored.
   - `saveSnapshot: true` (the default) stores today's register in the named key-value store `uk-visa-sponsor-register` in your Apify account, so next week's run compares with it.
   - Optional filters from the input schema also work in changes mode: `organisationName`, `townCity`, `county`, `route`, `rating` (`any`, `A`, `B`).
3. **Run Actor (sync)** calls `POST https://api.apify.com/v2/acts/viktorov_aa~uk-visa-sponsor-register/run-sync-get-dataset-items?timeout=300` and returns the dataset rows.
4. **Keep added sponsors** keeps rows with `changeType === "added"` and these fields: `organisationName`, `townCity`, `county`, `currentLicences`, `routesAdded`, `workerRating`, `temporaryWorkerRating`, `previousRegisterDate`, `registerDate`.
5. **Build message** makes one text listing. If nothing was added, it returns no items, so a notification node after it sends nothing.

Connect your own notification node (email, Slack, Telegram, Google Sheets, ...) after **Build message**.

## Setup in n8n

1. Import `n8n-workflow.json` (Workflows -> Import from file, or paste the JSON onto the canvas).
2. Create a credential of type **Header Auth** with **Name** `Authorization` and **Value** `Bearer <YOUR_APIFY_TOKEN>` (your token is in Apify Console, Settings, API & Integrations). Select it in the **Run Actor (sync)** node.
3. Run the workflow once by hand. **The first `changes` run only saves a baseline and returns no rows.** From the next run after a GOV.UK update you get the differences. GOV.UK updates the register on working days, so a weekly run compares roughly one week.
4. Activate the workflow.

If a run hits your "Maximum cost per run" limit, the Actor stops early and the run status starts with `INCOMPLETE`; the rows delivered are then partial.

## MCP (Claude Desktop, Cursor and other MCP clients)

Add `mcp-config.json` to your MCP client. The server `https://mcp.apify.com?tools=viktorov_aa/uk-visa-sponsor-register` asks you to sign in to Apify (OAuth). Example prompt:

> Run the UK Visa Sponsor Register actor in changes mode with maxRows 5000 and list only the rows with changeType added, with town and routes.

## Sample output

Real `added` rows, register of 2026-12-11 compared with 2026-12-15 (4 days). In that comparison there were 461 changes: 187 added, 263 removed, 3 rating downgraded, 6 rating upgraded, 2 routes changed. Five added rows with clearly corporate names are shown in `sample-output.json`; one of them:

```json
{
  "changeType": "added",
  "organisationName": "515 Capital Limited",
  "townCity": "London",
  "county": null,
  "previousLicences": null,
  "currentLicences": ["Worker (A rating)"],
  "routesAdded": ["Skilled Worker"],
  "routesRemoved": [],
  "workerRating": "A",
  "previousWorkerRating": null,
  "temporaryWorkerRating": null,
  "previousTemporaryWorkerRating": null,
  "previousRegisterDate": "2026-12-11",
  "registerDate": "2026-12-15",
  "sourceUrl": null,
  "licence": "Open Government Licence v3.0 (Home Office, GOV.UK)"
}
```

The register lists organisations. A small share of entries are sole traders, whose names can be personal names; treat exported names accordingly. The data does not say why a sponsor was removed.

## Cost (Free plan prices, pay per event)

- `changes` mode: **$0.002 per stored change row**, plus a start fee of $0.00005 per run.
- Every change row counts, not only the added ones. The 4-day comparison above had 461 changes, about **$0.92**. The Actor README gives about 150 changes for a typical daily run (about $0.30).
- The first (baseline) run stores no rows, so it costs only the start fee.
- Apify platform usage comes on top and is small for this Actor. Apify's free plan includes monthly credit.

Checked on 2026-12-25 against the Actor's public input schema and dataset schema and the public Actor record (pricing).
