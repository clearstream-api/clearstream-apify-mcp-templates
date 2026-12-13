# Clay.com B2B Lead Enrichment Waterfall (10× Cheaper via ClearStream Apify HTTP API)

Replace expensive `$0.05–$0.20/row` Clay credits with **`$0.00069–$0.0029/row`** direct HTTP API calls to `@clearstream` 256 MB pure-HTTP Apify Actors (`$5/mo` free credit included on every Apify account).

## Step 1 — Enrich LinkedIn Company + Live Website Emails (`$2.90 / 1,000` = `$0.0029/row`)

Add an **HTTP API** enrichment column in Clay:
- **Method:** `POST`
- **Endpoint:** `https://api.apify.com/v2/acts/clearstream~linkedin-company-scraper-api/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN`
- **Headers:** `Content-Type: application/json`
- **Body:**
```json
{
  "companies": ["{{Company LinkedIn URL or Domain}}"],
  "enrichWebsiteContacts": true
}
```
Returns headcount, industry, HQ, live website emails, phone numbers, social links, 40+ tech signatures, and an `A+`–`D` B2B lead score.

## Step 2 — Verify Extracted Emails Before Outbound (`$0.69 / 1,000` = `$0.00069/row`)

Add a second **HTTP API** column:
- **Method:** `POST`
- **Endpoint:** `https://api.apify.com/v2/acts/clearstream~email-verifier-smtp-mx-api/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN`
- **Body:**
```json
{
  "emails": ["{{Extracted Email}}"],
  "enableCatchAllCheck": true,
  "enableSmtpCheck": false
}
```
Returns MX/SPF/DMARC status, gateway (`Microsoft 365`, `Google Workspace`, `Proofpoint`, `Mimecast`), disposable/role-account flags, and deliverability score.

## Step 3 — Detect Active Ad Spend & Hiring Intent (Optional Whale Signals)

- **LinkedIn Ad Library Spend Spy (`$2.20/1k`):** `POST https://api.apify.com/v2/acts/clearstream~linkedin-ad-library-api/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN` with `{"advertisers": ["{{Company Name}}"], "countries": ["US", "DE"], "maxAdsPerQuery": 10}`
- **ATS Open Roles (`$3.50/1k` — Greenhouse, Lever, Ashby):** `POST https://api.apify.com/v2/acts/clearstream~ats-tech-jobs-boards-api/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN` with `{"greenhouseBoards": ["{{Company Slug}}"], "maxJobsPerSource": 15}`
