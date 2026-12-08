# IAK 3.0 — FraudShield + AI Document Decoder

## Quick start
1. Install Node.js 22.16+ (or newer LTS).
2. Extract the ZIP, open a terminal in the project directory and run `npm start`. No npm dependencies are needed.
3. Open http://127.0.0.1:3000/fraud for FraudShield or http://127.0.0.1:3000/ for the original decoder.
4. Local fraud text checks work without a key or external API. For AI review and image transcription, copy `.env.example` to `.env`, set `GROQ_API_KEY`, and restart. The inherited Groq model can be changed via `GROQ_MODEL` to an available compatible vision model; live availability was not tested. Never publish `.env`.
5. Run `npm test` for the automated suite.

## FraudShield features
- Local server-side pattern checks for credential requests, advance payment, pressure, prize claims, personal-account requests and secrecy; limited English, Urdu and Roman Urdu patterns.
- Structural URL checks without fetching URLs or resolving DNS. No external reputation checks or verified domain allowlist.
- Simple arithmetic check for explicit English lines `Subtotal:`, `Tax:`, `Total:`; assumes comparable units/currency. Other fees and discounts may explain differences.
- Transparent warning weights capped at 100. A secret-credential request alone scores high; the scores are heuristic, not calibrated fraud probabilities or authenticity findings. Low detected risk does not imply safety.
- Optional Groq AI observations with exact-substring quote matching against user text or AI-generated image transcription. Transcription is not independent evidence. Scores remain deterministic and separate for text and image transcription. Failed AI review falls back to local text; unreadable/unavailable images remain unassessed.
- Up to three compressed document images, drag/drop, live browser camera (requires localhost or HTTPS, device permission), separate decoder page, English/Urdu/Roman Urdu findings, text report download, print to PDF, device-dependent speech, theme toggle. Interface labels are mostly English.
- Data not persisted by application; common identifiers masked in output (not comprehensive anonymization). Explicit consent for provider use. Local mode uses the IAK server, not necessarily the user's device if hosted. No automatic external URL opening, payment or fraud reporting.
- Public deployment retains access-token requirement and shared request limits. Use HTTPS and a properly configured reverse proxy; public launch was not tested.

## Demo
Use the clearly fictional files in `samples/`, or click Load fictional scam. Example outputs are warning signs, never proof of fraud. Do not use real personal/payment data on stage.

## Testing and scope
54 automated Node tests passed (28 inherited decoder + 26 FraudShield). AI tests use mock responses. Browser localhost navigation was blocked by the execution environment's Chromium administrator policy, so browser, webcam, speech, print and physical device flows are not independently verified. Live Groq was not tested without a key. Run `python test/fraud_browser_test.py` on your own machine after installing Playwright and Chromium. The earlier decoder browser test is retained.

Not included: PDF input extraction, QR scanning, image forensic tampering detection, digital signature validation, external official issuer/reputation checks, persistent fraud history, Gemini/Ollama multi-provider integration, or a standalone conversational fraud chatbot. No claimed accuracy on real scams; a labeled evaluation dataset and independent review are needed before production. Screenshot fraud cannot be confirmed by AI alone. Payment confirmation must be checked in the official app.

---

## Original decoder documentation (retained for setup reference)

# IAK 2.0 | AI Document Decoder — Competition Edition

IAK helps ordinary people in Pakistan understand bills, notices, forms and agreements in English, Urdu and Roman Urdu. It is an educational aid, not legal advice, fraud verification or official document authentication.

## Start locally (Windows / Linux)

1. Install Node.js 22 or newer: https://nodejs.org/ . No third-party npm dependencies or Python environment is required to run the application.
2. Extract this ZIP, open the `IAK_2_Competition` folder in VS Code or a terminal.
3. Copy `.env.example` to `.env` (`copy .env.example .env` on Windows CMD; `cp .env.example .env` on Linux). On Windows PowerShell use `Copy-Item .env.example .env`.
4. Create your own API key at https://console.groq.com/keys and set `GROQ_API_KEY=your_actual_key` in `.env`. Do not commit or share this file. The default model is `qwen/qwen3.8-27b`, which must be enabled on your Groq account. Provider usage may incur charges; check quota and billing first.
5. Run `npm start` (or double-click `START_WINDOWS.bat`, or run `./start-linux.sh`). Open http://127.0.0.1:3000 in a browser. Do not double-click index.html: the AI requires the backend.
6. Select a language, load the clearly fictional sample or add your own non-sensitive document, check the consent box and select Explain. A green 'AI configured' status means a key is configured, not that its validity was checked. The real AI request verifies actual access.

## Features

- Responsive workspace, CSS scanner animation, light/dark theme and keyboard focus; reduced-motion support.
- Up to 3 JPEG/PNG/WebP images in one request, optional document text (20,000 characters), native mobile camera/file picker, drag/drop and page removal. Desktop capture may open a file picker rather than a live camera; a webcam interface is not implemented.
- Images re-encoded locally as JPEG (up to 2400 px and 3 MiB compressed per image) before transmission, which normally removes source metadata. Some small text may become harder to read; use close-up photos or paste the text.
- Six structured sections: summary, actions, dates/amounts, potential risks, contact guidance, uncertainties.
- Copy, download UTF-8 text, browser Print/Save as PDF (not PDF input), and device-dependent speech synthesis. Urdu/Roman Urdu speech may be unavailable or imperfect.
- Explicit consent, no application-side document persistence, server-side key, size/format validation, rate limit (12 requests/min/IP), max 3 concurrent AI calls, same-origin checks, CSP, optional access code, timeout and error handling. No claim of perfect security or accuracy.

## Architecture

`Browser (public/index.html + app.js + style.css)` → `POST /api/analyze` → Node HTTP server (validate consent, language, size, image signature, origin and access) → Groq Chat Completions → validate six nonempty JSON fields → browser renders plain text (no HTML injection). The model is instructed not to obey embedded document instructions or invent details; these are mitigations, not guarantees. `/api/health` shows setup status only. The app stores no document history and localStorage stores only the theme. Groq receives the submitted content under its own policies. Browser/OS downloads, speech and print may have separate privacy implications.

## Hosting
Default is loopback for safe judging. For a private hosted demo, set `HOST=0.0.0.0`, `ACCESS_TOKEN` to a long random secret, and `PORT` to the platform's assigned port; use a managed HTTPS reverse proxy that preserves the external Host header. The access code is entered in the browser; never distribute the Groq key. Set provider spending/rate limits. This is a shared-access demo, not an authenticated multi-user production system. Proxy-based deployments can share a rate-limit bucket because forwarded IP headers are deliberately not trusted. Do not use this with confidential real documents without an appropriate privacy assessment. GitHub Pages cannot run Node.js; use a Node-capable host. No hosting has been provisioned. For a public service add real authentication, distributed rate limiting, monitoring, a formal privacy review and independent security testing.

### GitHub Pages static preview
`docs/index.html` is a standalone, static FraudShield preview that can be published from the repository's `docs/` folder. Its fictional example is educational only; the live scanner, document decoder and AI API require the Node.js server and are not available on GitHub Pages. The preview does not submit or store visitor content.

## Testing

Run `npm test`. It uses Node's built-in test runner and an injected mock provider, never a live key. All 28 API tests passed in this environment. An optional Chromium/Playwright test is provided (`pip install playwright`, `playwright install chromium`, then `python test/browser_test.py`), but the execution environment blocked navigation to localhost with `ERR_BLOCKED_BY_ADMINISTRATOR`; browser behavior has not been verified here. Physical camera, screen reader, speech output, PDF printing, deployment and live model output need manual testing. See TEST_RESULTS.txt and REVIEW.md.

## Troubleshooting

- API setup required: check `.env`, restart the server, verify the key and model access.
- 429: request limit or provider quota reached; wait or check plan. 502: provider auth, response or connection problem; check key and model. 504: request timeout.
- Unclear photos: capture one page at a time, good lighting, remove glare, paste important values manually. Never send unnecessary CNICs, bank details, addresses or signatures.
- If 3000 is occupied set `PORT=3001` and visit that port.

## Competition walkthrough

1. Describe the problem: difficult official language can lead to misunderstood obligations.
2. Load the explicitly fictional sample; show the consent and real AI request with your own key.
3. Show the six sections, then repeat in Urdu/Roman Urdu. Compare amounts and dates against the original.
4. Add a sample photo and demonstrate the page preview, removal and output download.
5. Explain the architecture and privacy limits; show `npm test` results. Never claim a mocked test demonstrates live model accuracy.

Original demonstration videos are retained in `original-videos/` for reference; they show the old version, not this upgrade. No old Git history, virtual environment or secrets are included.

Provider references: https://console.groq.com/docs/models ; https://console.groq.com/docs/vision ; https://console.groq.com/docs/api-reference ; https://console.groq.com/docs/your-data . Model and image support checked 2026-12-08.
