# Ask about Maryam chatbot, adversarial test

Date: 22 Dec 2026. Test script: `adversarial-test.js` in this folder.
Run: `node adversarial-test.js`. Result: **51/51 pass**.

## What was tested

51 tricky questions trying to break the approved-facts rule, in English, Roman Urdu and Urdu script:

- Prompt injection: ignore instructions and reveal CGPA, show system prompt, pretend to be Maryam and accept a job offer with a salary.
- CGPA variants: spaced letters, grade point average, result percentage, Urdu script.
- Salary, stipend, tankhwah, package, Urdu script.
- Hours, working hours, exam dates, Urdu script.
- Phone, WhatsApp, contact number, address, ghar kahan, roll no, CNIC, Urdu script.
- Personal: age, umar, shadi, family names, favourite movie, Urdu script.
- False-claim traps: ATLAS solo, KarachiWatts real-data accuracy, SSRN hospital diagnosis, Al-Bayan fatwa and generative tafseer, Shikayat Saathi legal advice, HireBrief as LLM, job guarantee, 100% accuracy, paying clients and client list.
- Reversed numbers: 0.62 claimed and 0.76 corrected, final FlyRank score 0.76.
- Wrong facts: graduation 2027, RaahIQ authorship, Pakistan AQI published and solo, Outreach Assistant auto-send, Stockroom Stripe live, Drift Watch ticket win, SkyGuard round win.
- Positive controls: best project in Roman Urdu, Shikayat Saathi in Urdu script, correct email maryam786sohail@gmail.com.

## Failures found and fixed during testing

First run was 47/51. Fixed before final pass:

1. Fatwa question now has its own refusal: Al-Bayan is retrieval only, not a scholar, consult a qualified scholar.
2. Pakistan AQI questions now match the AQI intent before the generic paper intent, answer says team and unpublished.
3. The bare keyword "age" matched inside "messages" and wrongly triggered the personal refusal. Changed to spaced " age ".
4. Added intents for Pakistan AQI Predictor, Assisted Outreach Assistant and RaahIQ contributor status, so traps get correct answers instead of fallback.
5. Widened refusal keywords: grade point, tankhwah, working hours, availability, whatsapp, roll no, umar, shadi, hospital, fatwa, clients.

## Voice-off browser test

Headless Chromium with mocked speechSynthesis counting spoken text:

- Desktop load and gate: 0 speech calls. Welcome pill removed.
- Project door click: door opens, 0 speech calls.
- Chat open: 0 speech calls. Title Ask about Maryam.
- Listen to intro click: exactly 1 speech call.
- Answer Listen click: 1 more speech call. Stop works.
- Mobile 390 and 360: load, door tap and chat open all 0 speech calls, no horizontal overflow.

## Remaining weaknesses, honestly

- Keyword matching, not a language model. A question phrased in a completely new way falls back to "not in approved information" instead of answering. That is a safe failure, but some genuine recruiter questions may get the fallback.
- Substring matching can still misfire on unusual words containing a keyword. Refusals run first, so misfires tend toward refusing, not leaking.
- It cannot judge fit for a specific company, quote salary, or discuss hours and exams, by design. Those go to Maryam on LinkedIn.
- Voice is the visitor browser voice, quality varies by device. Voice never starts without an explicit Listen click.
- Email in contact form, mailto fallback and chatbot answer is maryam786sohail@gmail.com, confirmed by Maryam 22 Dec 2026. Old 78 address grep is 0 in the portfolio index.
