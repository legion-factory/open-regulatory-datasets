# Weekly alert on new 1-star Chrome Web Store reviews: n8n workflow + MCP config

Template for the Apify Actor [`viktorov_aa/chrome-web-store-reviews`](https://apify.com/viktorov_aa/chrome-web-store-reviews?utm_source=github&utm_medium=template&utm_campaign=chrome-web-store-reviews).
Once a week it reads the reviews of the extensions you list and keeps only the **1-star reviews from the last 7 days**, then builds one alert message.

Files:

| File | What it is |
| --- | --- |
| `n8n-workflow.json` | n8n workflow to import (Schedule Trigger -> Actor input -> HTTP Request to the Apify API -> keep 1-star reviews -> build alert) |
| `mcp-config.json` | MCP client config that exposes this Actor through the Apify MCP server |
| `sample-output.json` | Real rows from a run for the Dark Reader extension on 2026-12-12 |
| `sample-message.txt` | What the "Build alert" node produces from 1-star rows |

No tokens are stored in these files.

## How it works

1. **Every Monday 09:00** (schedule trigger; change as you like).
2. **Actor input** sets the extension list and computes `reviewsSince` = today minus 7 days. Edit `EXTENSIONS` in this node; each entry is an extension id (32 letters) or a Chrome Web Store detail URL. The generated input looks like:

   ```json
   {
     "extensions": ["eimadpbcbfnmbkopoojfekhnkhdbieeh"],
     "reviewSort": "recent",
     "minRating": 1,
     "maxRating": 1,
     "reviewsSince": "2026-12-18",
     "maxReviewsPerExtension": 100,
     "maxRows": 125
   }
   ```

   - `reviewSort: "recent"` reads newest first; together with `reviewsSince` the Actor stops at the first older review.
   - `minRating: 1` and `maxRating: 1` keep only 1-star reviews.
   - `maxRows` caps all output rows together (one extension row per extension plus reviews); the default of 25 is too low for several extensions.
3. **Run Actor (sync)** calls `POST https://api.apify.com/v2/acts/viktorov_aa~chrome-web-store-reviews/run-sync-get-dataset-items?timeout=300`.
4. **Keep 1-star reviews** keeps rows with `type === "review"` and `rating === 1`, with the fields `extensionId`, `extensionName`, `url`, `reviewId`, `rating`, `text`, `date`, `helpfulCount`, `extensionVersion`, `developerReply`, plus the extension's average `rating` from its `type === "extension"` row. Rows with `type === "error"` are passed on as an `errors` item. The reviewer display name (`author`) is deliberately not passed on.
5. **Build alert** makes one message per run, grouped by extension. If there are no new 1-star reviews, it returns no items, so nothing is sent.

Connect your own notification node after **Build alert**.

## Setup in n8n

1. Import `n8n-workflow.json`.
2. Create a credential of type **Header Auth** with **Name** `Authorization` and **Value** `Bearer <YOUR_APIFY_TOKEN>` (Apify Console, Settings, API & Integrations). Select it in **Run Actor (sync)**.
3. Put your extension ids into `EXTENSIONS` in **Actor input**, test once, then activate.

Only reviews that have text appear in the store's review list, so star ratings given without text are not returned. If a run hits your "Maximum cost per run" limit, the status starts with `INCOMPLETE` and the result is partial.

## MCP (Claude Desktop, Cursor and other MCP clients)

Add `mcp-config.json` to your MCP client. The server `https://mcp.apify.com?tools=viktorov_aa/chrome-web-store-reviews` asks you to sign in to Apify (OAuth). Example prompt:

> Run Chrome Web Store Reviews Scraper for extension <id> with reviewSort recent, minRating 1, maxRating 1 and reviewsSince <date 7 days ago>; list the date, version and text of each 1-star review.

## Sample output

From a real run on 2026-12-12 for Dark Reader (that run used `reviewSort: "lowest"`, `maxRating: 2`, `maxReviewsPerExtension: 9`; the weekly template uses `recent` + `reviewsSince`, which returns the same review fields but only recent 1-star reviews). Extension row, shortened:

```json
{
  "type": "extension",
  "extensionId": "eimadpbcbfnmbkopoojfekhnkhdbieeh",
  "name": "Dark Reader",
  "rating": 4.281,
  "ratingCount": 13330,
  "ratingDistribution": {"1": 479, "2": 245, "3": 473, "4": 1058, "5": 11076},
  "users": 7000000,
  "version": "4.9.135",
  "lastUpdated": "2026-11-06"
}
```

A 1-star review row (reviewer name omitted):

```json
{
  "type": "review",
  "extensionId": "eimadpbcbfnmbkopoojfekhnkhdbieeh",
  "extensionName": "Dark Reader",
  "url": "https://chromewebstore.google.com/detail/eimadpbcbfnmbkopoojfekhnkhdbieeh/reviews",
  "reviewId": "dbe8595f-c255-4eeb-a39c-4d5ff9682838",
  "rating": 1,
  "text": "It affect the speed of opening a site. I notice every page bcome slower to load because of this extension",
  "date": "2026-11-26",
  "updatedAt": null,
  "helpfulCount": 5,
  "extensionVersion": "4.9.135",
  "language": "en",
  "developerReply": null,
  "developerReplyDate": null
}
```

## Cost (Free plan prices, pay per event)

- **$0.001 per stored extension row** and **$0.0003 per stored review**, plus a start fee of $0.00005 per run.
- Example: one extension and 9 reviews cost 1 x $0.001 + 9 x $0.0003 = **$0.0037** (the sample run above).
- Worst case for the template with one extension: 1 extension row + 100 one-star reviews = **about $0.031** per weekly run. A normal week has far fewer new 1-star reviews.
- Apify platform usage comes on top and is small (about $0.0005 of compute for the sample run). Apify's free plan includes monthly credit.

Checked on 2026-12-25 and rechecked on 2026-12-26 against the Actor's public input schema and dataset schema and the public Actor record (pricing).
