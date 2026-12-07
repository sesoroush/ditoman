# Ditoman membership & fact-check — draft implementation
Issue #27; beta branch, not deployed. Site content remains public, new member tools require verified email.

## What this implementation does
- Passwordless verified email OTP via Supabase Auth. CAPTCHA configuration is required; the client is disabled until configured. No service secrets in browser or Git. Session is in memory; reload requires sign-in (persistent secure session is a later UX task).
- Separate affirmative newsletter choice; no prechecked consent. Store timestamp, version, account ID and email hash, withdraw any time. Server-only export returns verified emails whose latest choice is opt-in and whose current email matches. Never export every account as a marketing list. Admin export/UI, access audit, unsubscribe link and actual newsletter provider are NOT implemented yet.
- Google Fact Check Claim Search API only: retrieves third-party published checks with attributed ratings, source, date and link. No new independent verdict. No hit is not false or true. New live research + AI synthesis is a later stage; it must cite actual evidence and support human review/corrections. User claims are sent to Google; no raw claim logging or storage in this application. No URL fetch and no images/files.
- 500 Unicode characters per claim, 3 provider attempts/day/member and 100/day globally (UTC). Atomic database lock prevents concurrent quota bypass. No direct public table access. Limits are initial proposed values.
- Learn & Earn: schema for server-scored reward claims, unique account and wallet per campaign. No client writes or automated payouts. Current live browser test/manual rewards untouched. Before gating claims, move scoring to server and protect question bank, verify eligibility (one person not just one email), transactional campaign cap, manual payout and legal/compliance review. Do not collect seed phrases, private keys or wallet signing secrets. Data retention/deletion policy must reconcile necessary payout records with user rights.

## Activation checklist (not yet done)
1. Owner chooses an EU-region Supabase project and confirms budget/data processing agreement, subprocessor list, international transfer safeguards and availability for users in Iran. Configure custom SMTP/verified sender, OTP email template with numeric token, short expiry, redirect allowlist, CAPTCHA (Turnstile), provider/IP/account rate limits; test Iranian access. Do not enable SMS until cost, country coverage and abuse controls are approved.
2. Apply SQL only to a reviewed staging project; test RLS, service-only RPCs and parallel quota calls. Verify pgcrypto schema, OTP flow, CORS, error handling and no accidental PII logs; test invalid/expired tokens, opt-in and withdrawal, email change, quota race, malicious inputs, no-match, provider outage, account deletion, mobile RTL and keyboard use. Run `deno test supabase/functions/fact-check/core_test.ts`.
3. Configure Google Fact Check Tools API in a restricted server-side project/key, enable strict provider quota and billing alerts; Google key is not a browser key. Set `GOOGLE_FACTCHECK_API_KEY` in Supabase Edge secrets, not repository. Verify Google accepts the X-Goog-Api-Key header in staging; if not, use documented restricted query key only server-side, with URL logging disabled.
4. Owner confirms data controller, contact, purposes, lawful basis, retention and deletion/export, children/age policy, newsletter opt-in text and withdrawal mechanism, provider disclosures, security and GDPR/ePrivacy legal review before collection. Publish complete privacy notice; add visible unsubscribe links and authenticated preference access. Do not require marketing consent to get a tool or token. Do not retain politically sensitive or personal claims in audience profiles. Existing guide is public and does not collect data.
5. Populate only public Supabase URL, anon/publishable key and Turnstile site key in config; set enabled=true only after the above tests, privacy notice and approval. No service_role or Google key in frontend. Deploy functions and migration via authorised owner console/CLI. Do not activate from GitHub Pages alone.
6. Extend to 10 languages using existing translation pipeline; provide phone OTP only after review. Optional CRM export is restricted to contacts who opted in. Account export/delete flow and audit logging must be in place before production.

## References
- https://supabase.com/docs/guides/auth/auth-email-passwordless
- https://supabase.com/docs/guides/auth/auth-captcha
- https://developers.google.com/fact-check/tools/api/reference/rest/v1alpha1/claims/search
- https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/legal-grounds-processing-data_en
- https://www.ifcncodeofprinciples.poynter.org/the-commitments

No paid service, external account, database, SMTP, Google API or token payout has been activated by this change. Code is untested against a deployed project.
