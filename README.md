# Open regulatory datasets: EDQM CEP, FDA Orange Book, Paragraph IV, OPDP untitled letters, EMA medicines

Small, free snapshots of public regulatory data from the pharma and drug-patent world, as CSV and JSON. **Updated December 2026** (FDA and EDQM files taken on 22 December 2026, EMA files on 23 December 2026). They are meant for a quick look, a prototype or a spreadsheet; each file links to an Apify Actor that returns the **full and fresh** version of the same data.

| File (CSV + JSON in `data/`) | What it is | Rows | Source | Fresh and full data |
| --- | --- | --- | --- | --- |
| `edqm-cep-certificates-newest-500` | The 500 most recently issued Certificates of Suitability (CEP) to the European Pharmacopoeia, issued 2026-09-28 to 2026-12-18, all with status Valid | 500 of 9,640 | [EDQM Certification Online Database](https://extranet.edqm.eu/publications/recherches_CEP.shtml), daily file | [EDQM CEP Actor](https://apify.com/viktorov_aa/edqm-cep-certificates?utm_source=github&utm_medium=dataset&utm_campaign=edqm-cep-certificates) |
| `fda-orange-book-loe-2027-2030` | Prescription new-drug (NDA) product strengths in the Orange Book whose loss-of-exclusivity date falls in 2027 to 2030, with patents and exclusivity | 400 of 414 matching | [FDA Orange Book data files](https://www.fda.gov/drugs/drug-approvals-and-databases/orange-book-data-files), November 2026 edition (file dated 2026-12-11) | [FDA Orange Book Actor](https://apify.com/viktorov_aa/fda-orange-book?utm_source=github&utm_medium=dataset&utm_campaign=fda-orange-book) |
| `fda-paragraph-iv-newest-300` | The 300 most recent entries with a dated first submission in the FDA Paragraph IV certifications list (submissions back to 2021-08-16), with ANDA counts and 180-day exclusivity status | 300 of 1,661 | [FDA Paragraph IV list](https://www.fda.gov/drugs/abbreviated-new-drug-application-anda/patent-certifications-and-suitability-petitions), list of 7 December 2026 | [FDA Paragraph IV Actor](https://apify.com/viktorov_aa/fda-paragraph-iv-scraper?utm_source=github&utm_medium=dataset&utm_campaign=fda-paragraph-iv-scraper) |
| `fda-opdp-untitled-letters-full-table` | The whole public FDA OPDP untitled-letters table (letters on prescription-drug promotion), 2017-05-18 to 2026-11-25, with links to the letter PDFs | 122 (complete) | [FDA untitled letters page](https://www.fda.gov/drugs/warning-letters-and-notice-violation-letters-pharmaceutical-companies/untitled-letters) | [FDA OPDP Untitled Letters Actor](https://apify.com/viktorov_aa/fda-untitled-letters?utm_source=github&utm_medium=dataset&utm_campaign=fda-untitled-letters) |
| `ema-epar-newest-authorised-300` | The 300 most recently authorised medicines in the official EMA medicines list (marketing authorisation dates 2023-11-06 to 2026-12-09, all human), with INN, ATC code, holder, regulatory flags and EPAR document counts | 300 of 2,778 (1,571 authorised with a date) | [EMA JSON data dumps](https://www.ema.europa.eu/en/about-us/about-website/download-website-data-json-data-format), medicines dump of 2026-12-23 06:07 UTC | [EMA Medicines and EPAR Actor](https://apify.com/viktorov_aa/ema-epar?utm_source=github&utm_medium=dataset&utm_campaign=ema-epar) |

## Get a fresh snapshot

The script [`refresh_latest.py`](refresh_latest.py) in this repository runs the matching Apify Actor for any of the five datasets on your own Apify account and saves a fresh copy as CSV or JSON:

```bash
export APIFY_TOKEN=...                          # your own Apify API token
python refresh_latest.py --list                 # datasets and their Actors
python refresh_latest.py fda-orange-book        # 25 rows by default; --limit N for more, --out fresh.json for JSON
```

The Actors are pay-per-result and each run is charged to your Apify account. On the Free plan the default 25-row run costs about $0.025 (EDQM CEP), $0.05 (Orange Book, Paragraph IV, EMA) or $0.125 (OPDP untitled letters). The script uses only the Python standard library.

## Terms of the source data

Checked on 7 December 2026 before publishing. This is not legal advice; check the source terms for your own use.

- **EDQM (CEP).** EDQM states on its database page that all information "may be freely used, including for the commercial purposes, provided that proper credit to the data base is given, the original information is not altered or distorted, and such use is accompanied by the disclaimer that the EDQM/Council of Europe bears no liability for any consequence arising from such use." Credit: **EDQM / Council of Europe, Certification Online Database**. **The EDQM/Council of Europe bears no liability for any consequence arising from the use of this data.** Every row keeps the original text in the `*Text` fields and the credit in `source`. The ISO dates are a convenience copy. Please keep the credit and the disclaimer if you reuse the file.
- **FDA (Orange Book, Paragraph IV list, untitled letters).** FDA states that, unless otherwise noted, the contents of fda.gov are not copyrighted, are in the public domain and may be reused without permission; credit is appreciated but not required ([FDA website policies](https://www.fda.gov/about-fda/about-website/website-policies)). The `lossOfExclusivityDate` and `loeYear` columns in the Orange Book file are **calculated by the Actor** from patent and exclusivity dates; they are not an FDA field and not legal or investment advice. FDA recommends linking to the source because the data changes; every row has a `sourceUrl`.
- **EMA (medicines and EPAR documents).** EMA's [legal notice](https://www.ema.europa.eu/en/about-us/legal-notice) states: "Information and documents made available on EMA's webpages are public and may be reproduced and / or distributed, totally or in part, irrespective of the means and / or the formats used, for non-commercial and commercial purposes, provided that EMA is always acknowledged as the source of the material. Such acknowledgement must be included in each copy of the material." Credit: **European Medicines Agency (EMA)**, official JSON dumps, https://www.ema.europa.eu/en/about-us/about-website/download-website-data-json-data-format. EMA has not reviewed or endorsed this file. Checked on 23 December 2026.
- **SEC no-action letters.** Not included here. They are on the SEC website and the [SEC letters Actor](https://apify.com/viktorov_aa/sec-no-action-letters?utm_source=github&utm_medium=dataset&utm_campaign=sec-no-action-letters) reads them, but I did not find an explicit redistribution statement I was willing to rely on, so there is no sample file.

## Columns

- **EDQM:** `monographNumber`, `substance`, `cepType`, `holder` (name, city and country code as EDQM prints it), `country`, `holderSporId`, `cepNumber` (with revision), `issueDate`, `status`, `renewalDue`, `endDate`, `closureDate`, matching `*Text` fields as EDQM printed them, `source` (credit and disclaimer), `sourceUrl`.
- **Orange Book:** `ingredient`, `tradeName`, `applicant`, `dosageForm`, `route`, `strength`, `applicationType`/`applicationNumber`/`productNumber`, `teCode`, `approvalDate`, `rld`/`rs` flags, `marketingStatus`, `patentCount`, `patents` (JSON list with number, expiry, use code and flags), `exclusivity` (JSON list), `latestPatentExpiry`, `latestExclusivityExpiry`, `lossOfExclusivityDate`, `loeYear`, `hasPatent`, `hasExclusivity`.
- **Paragraph IV:** `drugName`, `dosageForm`, `strength`, `rldNda`, `submissionDate`, `andaCount`, `exclusivityStatus`, `exclusivityDecisionDate`, `firstApplicantApprovalDate`, `firstCommercialMarketingDate`, `lastQualifyingPatentExpiry`, `listTitle`, `sourceUrl`.
- **Untitled letters:** `issuedDate`, `company`, `normalizedCompany`, `product`, `issue`, `letterUrl`, `promotionalMaterialUrls`, `responseLetterUrl`, `closeoutLetterUrl`, `sourceUrl`.

- **EMA:** `category`, `name`, `emaProductNumber`, `medicineStatus`, `inn`, `activeSubstance`, `therapeuticArea` (JSON list), `atcCode`/`atcvetCode`, `pharmacotherapeuticGroup`, `holder`, `marketingAuthorisationDate`, `europeanCommissionDecisionDate`, `lastUpdatedDate`, flags `orphanMedicine`, `biosimilar`, `generic`, `advancedTherapy`, `conditionalApproval`, `primePriorityMedicine`, `additionalMonitoring`, `documentCount`, `hasPublicAssessmentReport`, `hasProductInformation`, `medicineUrl`, `dumpTimestamp`, `sourceUrl`.

In the CSV files, list and object columns are stored as compact JSON text.

## How these files were made

Each file is the output of the matching Actor (source code in [legion-factory/apify-actors](https://github.com/legion-factory/apify-actors), `python-actors/`), run once against the official source on 22 December 2026, and for EMA on 23 December 2026 (same parsing code, run locally), then filtered and cut to a row limit and written to CSV and JSON by `build_data.py` in this repository. Nothing was edited by hand.

## Need the full or fresh data?

These files are a snapshot and will go stale. The Actors read the official source on every run, can filter by substance, holder, country, date or status, and have a monitor mode that returns only new or changed rows:

- [EDQM CEP certificates](https://apify.com/viktorov_aa/edqm-cep-certificates?utm_source=github&utm_medium=dataset&utm_campaign=edqm-cep-certificates): all 9,640 certificates, filter by substance, holder, country, status.
- [FDA Orange Book: patents, exclusivity, LOE calendar](https://apify.com/viktorov_aa/fda-orange-book?utm_source=github&utm_medium=dataset&utm_campaign=fda-orange-book)
- [FDA Paragraph IV certifications](https://apify.com/viktorov_aa/fda-paragraph-iv-scraper?utm_source=github&utm_medium=dataset&utm_campaign=fda-paragraph-iv-scraper)
- [FDA OPDP untitled letters](https://apify.com/viktorov_aa/fda-untitled-letters?utm_source=github&utm_medium=dataset&utm_campaign=fda-untitled-letters)
- [EMA medicines and EPAR](https://apify.com/viktorov_aa/ema-epar?utm_source=github&utm_medium=dataset&utm_campaign=ema-epar): all 2,778 medicines with the EPAR document catalog, filter by name, INN, ATC, holder, status or type.
- Related: [FDA warning letters](https://apify.com/viktorov_aa/fda-warning-letters?utm_source=github&utm_medium=dataset&utm_campaign=fda-warning-letters), [FDA drug master files](https://apify.com/viktorov_aa/fda-drug-master-files-scraper?utm_source=github&utm_medium=dataset&utm_campaign=fda-drug-master-files-scraper), [SEC no-action letters](https://apify.com/viktorov_aa/sec-no-action-letters?utm_source=github&utm_medium=dataset&utm_campaign=sec-no-action-letters)

The Actors are pay-per-result and Apify's free plan includes monthly credit for small runs. Found an error in a file or want another slice? Open an issue here.

## Get fresh data with your AI agent

**Need fresh data?** Send this page to your AI agent, or paste this prompt:

> Fetch the latest <EDQM CEP / FDA Orange Book / FDA Paragraph IV / OPDP untitled letters / EMA medicines and EPAR> data using the matching Apify Actor from https://github.com/legion-factory/open-regulatory-datasets and export it as CSV/JSON.

<details>
<summary>For AI agents: Apify MCP and API quick reference</summary>

- **Apify MCP endpoint:** `https://mcp.apify.com`
- **REST API (sync dataset items, needs your Apify token):** `POST https://api.apify.com/v2/acts/viktorov_aa~<actor-slug>/run-sync-get-dataset-items`

| Actor ID | Store page | Minimal JSON input |
| --- | --- | --- |
| `viktorov_aa/edqm-cep-certificates` | https://apify.com/viktorov_aa/edqm-cep-certificates?utm_source=github&utm_medium=dataset&utm_campaign=edqm-cep-certificates | `{"maxRecords": 25}` |
| `viktorov_aa/fda-orange-book` | https://apify.com/viktorov_aa/fda-orange-book?utm_source=github&utm_medium=dataset&utm_campaign=fda-orange-book | `{"maxProducts": 25}` |
| `viktorov_aa/fda-paragraph-iv-scraper` | https://apify.com/viktorov_aa/fda-paragraph-iv-scraper?utm_source=github&utm_medium=dataset&utm_campaign=fda-paragraph-iv-scraper | `{"maxRecords": 25}` |
| `viktorov_aa/fda-untitled-letters` | https://apify.com/viktorov_aa/fda-untitled-letters?utm_source=github&utm_medium=dataset&utm_campaign=fda-untitled-letters | `{"maxLetters": 25}` |
| `viktorov_aa/ema-epar` | https://apify.com/viktorov_aa/ema-epar?utm_source=github&utm_medium=dataset&utm_campaign=ema-epar | `{"maxMedicines": 25}` (full list: `{"category": "any", "medicineStatus": "any", "maxMedicines": 10000}`) |

The key output fields are the column headers of the matching file in `data/`. The Actors are pay-per-result and maintained by the publisher of this repository.

</details>

## FDA Orange Book via Apify MCP

Which prescription product strengths have a calculated loss-of-exclusivity date in 2027? Try this Python 3 example on our [November 2026 snapshot](https://github.com/legion-factory/open-regulatory-datasets/blob/1967af6114105b2e5c514fd0801f17b33b03e90e/data/fda-orange-book-loe-2027-2030.csv). It uses a sample of 400 NDA product-strength rows covering 2027–2030. No Apify account is needed for the CSV.

```python
import csv
from io import StringIO
from urllib.request import urlopen

url = "https://raw.githubusercontent.com/legion-factory/open-regulatory-datasets/1967af6114105b2e5c514fd0801f17b33b03e90e/data/fda-orange-book-loe-2027-2030.csv"
with urlopen(url, timeout=30) as response:
    rows = list(csv.DictReader(StringIO(response.read().decode("utf-8-sig"))))
selected = [row for row in rows if row["loeYear"] == "2027"]
dates = [row["lossOfExclusivityDate"] for row in selected]
print(len(selected), len({row["ingredient"] for row in selected}), min(dates), max(dates))
```

Expected output is `75 42 2027-01-01 2027-12-28`. The 75 matching rows have 42 distinct ingredient labels, including combinations. The last two values are the earliest and latest calculated dates in this subset. The calculation uses the later of the last listed patent expiry (excluding patents flagged for delisting) and the last listed exclusivity expiry. It cannot establish a generic launch date.

### Check a new edition

Connect your MCP client to `https://mcp.apify.com?tools=viktorov_aa/fda-orange-book` over Streamable HTTP. Sign in to Apify with OAuth or configure a Bearer token in your client's secret settings. [Apify hosts the MCP server](https://docs.apify.com/mcp). We maintain the [FDA Orange Book Actor](https://apify.com/viktorov_aa/fda-orange-book) it exposes.

Ask your assistant to run `viktorov_aa/fda-orange-book` with the following input and show the trade name, strength, listed patents, exclusivity dates and source edition for each result.

```json
{"applicationType":"N","marketingStatus":"RX","loeFrom":"2027-01-01","loeTo":"2027-12-31","maxProducts":25,"onlyNew":false}
```

This returns up to 25 matching rows from the current source. For a watchlist, narrow the filter by ingredient or application number. On the [Free plan](https://apify.com/viktorov_aa/fda-orange-book/pricing), 25 rows at $0.002 plus one default start at $0.00005 use $0.05005 of Apify credit. Check pricing before increasing the limit.

With `onlyNew: true`, a new monthly edition can return every matching row again. To identify actual changes between editions, compare complete results by `productKey`, checking the patent, exclusivity and calculated date fields. A capped sample can miss records.

## Automation templates

Copy-paste n8n workflow and MCP config for weekly new UK visa sponsors: [templates/uk-visa-sponsor-register-weekly-new-sponsors](templates/uk-visa-sponsor-register-weekly-new-sponsors/). Actor: [UK Visa Sponsor Register](https://apify.com/viktorov_aa/uk-visa-sponsor-register?utm_source=github&utm_medium=template&utm_campaign=uk-visa-sponsor-register).

Copy-paste n8n workflow and MCP config for a weekly alert on new 1-star Chrome Web Store reviews: [templates/chrome-web-store-reviews-1-star-alert](templates/chrome-web-store-reviews-1-star-alert/). Actor: [Chrome Web Store Reviews Scraper](https://apify.com/viktorov_aa/chrome-web-store-reviews?utm_source=github&utm_medium=template&utm_campaign=chrome-web-store-reviews).

## Related reading on legion-factory.dev

- EDQM CEP certificates: [Who holds CEP certificates: India 38%, China 18%. A look at all 9,600 EDQM records](https://legion-factory.dev/blog/en/products/edqm-cep-certificates/?utm_source=github&utm_medium=dataset&utm_campaign=edqm-cep-certificates) (Legion Factory blog)
- FDA Orange Book: [More from Legion Factory: our Apify actors and ready-made examples](https://legion-factory.dev/actors/?utm_source=github&utm_medium=dataset&utm_campaign=fda-orange-book) (Legion Factory)
- FDA Paragraph IV: [Export the FDA Paragraph IV certifications list: a ready-made example on Legion Factory](https://legion-factory.dev/actors/export-fda-paragraph-iv-list/?utm_source=github&utm_medium=dataset&utm_campaign=fda-paragraph-iv) (Legion Factory)
- FDA OPDP untitled letters: [52 letters on one day: what FDA’s untitled-letter table shows](https://legion-factory.dev/blog/en/products/fda-untitled-letters-sept-2025/?utm_source=github&utm_medium=dataset&utm_campaign=fda-opdp-untitled-letters) (Legion Factory blog)
- EMA medicines and EPAR: [The official EMA dump: 2,765 medicines and an EPAR report for 1,277 of 1,569](https://legion-factory.dev/blog/en/products/ema-epar-open-dataset/?utm_source=github&utm_medium=dataset&utm_campaign=ema-epar) (Legion Factory blog)

Published by [Legion Factory](https://legion-factory.dev/actors/).
