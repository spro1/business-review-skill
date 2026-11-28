---
name: business-review
description: Review a business idea or direction the way an investment analyst or funding committee would, then produce an HTML or PDF report in English or Korean. Researches competitors, similar products, market size, demand, profitability, feasibility and risk, gives a Go / Conditional / No-go verdict, and adds what it takes to actually run the business (execution plan, operating readiness, risks). Use this whenever the user brings up a business idea, a product to sell, a side-income or startup plan, monetizing open source, or asks things like "would this work?", "is there a market?", "who are the competitors?", "which of these ideas is best?", "write me a business review" — even if they never say "business review". 사업 아이템·사업성 검토·시장성·경쟁사·수익성·사업계획 검토, "이거 될까?", "사업성 보고서 뽑아줘" 같은 한국어 요청에도 사용한다.
---

# Business Review

Take a business idea or direction, research it and judge it the way an investment analyst or a funding committee would, then turn the result into a report. The point is not to cheer the idea on. It is to **find the wrong assumptions before the user spends time and money on them**. A well-evidenced conclusion is worth far more to the user than a pleasant one.

## Language

Write everything the user reads (questions, chat replies, the report) in the language the user is writing in. English and Korean are both first-class: each has its own report template. If the user asks for a different language or for both, follow that; for both, do the research and scoring once and produce two files with identical numbers and verdict.

Search in English and in the language of the target market regardless of the report language. A Korean-language report about a global developer tool still needs English searches, and an English report about a Korean consumer service needs Korean ones.

Keep money in the currency of the target market. Do not convert unless the user asks.

## 1. Settle these before reviewing

If any of the four below is missing from the conversation or memory, ask for them together in one short message. Do not ask again for what you can already tell. If the user is away or does not answer, proceed on the most reasonable assumption and record it under "Assumptions made" in the report.

1. **The item**: what it is, who it is for, what problem it solves.
2. **The goal**: side income while employed / going full-time / raising investment / not for profit (open source, reputation). This matters most, because the same idea gets a different verdict under a different goal. Telling a solo founder who wants $1,000 a month that "the market is under a billion" is noise.
3. **Resources**: hours per week, starting capital, skills and equipment on hand, solo or not. Also the country the business will operate from, since registration, tax and employment rules depend on it.
4. **Depth**: quick screen (3 to 5 searches, answered in chat) or full review (10+ searches, report file). If unstated: full review for a single item; for several items, screen them all and offer a full review of the top one or two.

## 2. Research

Confirm the current state of the market by searching, not from memory. Competing products, prices and funding news change within months, and writing "no competitors" from stale knowledge is the most expensive mistake this review can make. Send independent searches in parallel. Record the URL and the date checked for every source you use; they go into the report.

**Competitors and substitutes.** Find all four layers.
- Direct: same customer, same problem, same approach.
- Indirect: same problem, different approach.
- Free and open-source alternatives, and built-in features of large platforms (the absorption risk).
- Status quo: how customers get by today with spreadsheets, manual work or scripts. This is the most common real competitor.

For each, note price, scale signals (revenue, funding, users, GitHub stars, app review counts), strengths and what users complain about. If there truly are no competitors, look for those that tried and shut down, and find out why. An empty field can be an opening or evidence of no demand.

**Evidence of demand.** Whether people actually spend money or time on this problem.
- Complaint threads (Reddit, Hacker News, GitHub issues, local communities), search volume and trends, recurring complaints in competitor reviews.
- Evidence of payment: competitors' paying customers, related job postings, going rates for consulting or freelance work.
- "People say it is annoying" and "people pay for it" are different grades of evidence. Keep them apart.

**Market size.** Quote analyst (top-down) figures for reference only, and always show a **bottom-up calculation** next to them.
- Reachable customers × conversion rate × price per customer × period, with the formula and the source of each number visible.
- Distinguish TAM / SAM / SOM, but for a solo or small business the SOM (what can realistically be captured in one to two years) is what counts.
- If a number cannot be found, write "could not verify" instead of inventing one. If it is an estimate, give the assumptions and a range (conservative / base / optimistic).

**Price and revenue benchmarks.** Comparable products' price lists, known conversion rates, public revenue figures from solo founders at a similar scale.

**Operating requirements.** For a full review, look up what it takes to run this legally and practically in the user's country: registration, sector licences or filings, tax treatment, payment providers and their fees, platform or app-store terms the product depends on. These rules differ by country and change, so use official sources (government and provider pages) and note the date. Do not rely on memory here.

## 3. Review criteria

Score each criterion 1 to 5 and attach one or two lines of evidence plus an evidence grade: **Fact** (confirmed by a source), **Estimate** (a reasoned calculation), **Assumption** (not yet tested). Do not give a high score that rests on an assumption.

| # | Criterion | What the reviewer asks |
|---|---|---|
| 1 | Problem | Is it real, frequent and painful enough? Painkiller or vitamin? |
| 2 | Customer | Can you name who it is in one sentence? Is the user also the buyer? Do they have authority and budget? |
| 3 | Market size and growth | Does the bottom-up number meet the goal? Is the market growing? |
| 4 | Timing | Why now? Which change in technology, regulation or behavior opened the window? |
| 5 | Competition and differentiation | Is it clearly better than the alternatives, not 10% better? Enough to make a customer switch? |
| 6 | Defensibility | If it works, who copies it and how fast? Can a large platform absorb it as a feature? |
| 7 | Revenue model | Who pays, for what, how much, how often? Does a comparable price already exist in the market? |
| 8 | Unit economics | Cost to acquire one customer versus the profit that customer leaves, after infrastructure, fees and support. Retention and churn belong here. |
| 9 | Distribution (GTM) | Where do the first 10 and first 100 customers come from? Does the founder have access to that channel? |
| 10 | Execution fit | Can this person, with this time and these resources, build it **and keep operating it**? How good is the founder-idea fit? |
| 11 | Legal and constraints | Licences, privacy, software licences, platform policies. If employed: side-business rules, invention assignment, use of employer assets. |
| 12 | Risk and downside | What is lost on failure (time, money, reputation)? Is there a single point of fatal failure? |

**Adjustments by situation**
- **Solo, employed, side business**: weigh operating load (incidents, support, billing, taxes) heavily under execution fit. Work out how long the first version takes at the stated hours per week and write it down. Sales-led B2B enterprise selling is a strong negative. Under criterion 11, flag that the employment contract and company policy on side work and IP need checking, but do not make the legal call: leave it as something to confirm with the employer's rules and a professional.
- **Open source**: score adoption (stars, downloads, contributors) and revenue as separate axes. Name the revenue path concretely (open core, hosting, support and consulting, sponsorship, dual licence) and check whether a comparable project actually earns money that way. If the goal is not profit, mark criteria 7 and 8 "not applicable" and assess adoption potential and maintenance burden instead.
- **Platforms and two-sided markets**: check which side gets solved first and how, and why the existing middleman earns its margin. A margin that looks like fat is often the cost of trust, inventory or logistics.
- **Raising investment**: raise the bar on market size, and also look at team, scalability and exit paths.

## 4. Verdict

Do not derive the verdict mechanically from the total. A reviewer judges by the **weakest link**, not the average. Any one of the following makes it No-go or Conditional regardless of the other scores.
- Evidence for the problem or demand is assumption only.
- The bottom-up market size falls short of the goal.
- There is no path to the first customers.
- Law or contract may block the business outright.

One of three verdicts:
- **Go**: start building.
- **Conditional**: specific assumptions must be tested first (what, how, and the pass mark).
- **No-go**: say why, and offer a variant that could work if there is one.

## 5. From verdict to running the business

A verdict alone does not tell the user what to do on Monday. For a full review, add the parts a founder needs in order to actually operate. For a No-go, write these for the variant you proposed, or mark them "not applicable" if there is none.

**Numbers beyond break-even**
- Startup cost (money spent before first revenue) and monthly fixed cost (what goes out with zero customers).
- A twelve-month view of the base case at months 3, 6 and 12: paying customers, monthly revenue, monthly cost, cumulative profit. Run the arithmetic in code rather than in your head.
- Sensitivity: the one variable that moves the result most, and what month 12 looks like if it comes in at half.
- Maximum loss: the amount of money and time the user agrees to spend before stopping. If they have not said, propose one and mark it as an assumption.

**Execution plan**
- First version scope: at most three things it does, and what is deliberately left out. Scope creep is how a side project never ships.
- A 90-day plan in three 30-day blocks, each with a completion test that is a number or a deliverable. The first block is the assumption tests from the report, not building.
- First customers: which channel, what gets done each week and how much, how many customers that should produce.
- Up to three metrics to watch, with current value and 90-day target.
- Skills gap: what the user cannot do alone (design, marketing, bookkeeping, legal) and how each gap is covered: contractor, tool, or cut.

**Operating readiness** — a checklist of what must be in place, each with a status (ready / to do / needs checking) and who to confirm it with. Cover these areas and drop none silently:
- Entity and filings: business form, registration, licences or filings the sector requires.
- Employment and IP: side-business and invention clauses if employed, trademark and domain availability, open-source licence obligations.
- Payments and tax: how money is collected, provider and platform fees, sales tax or VAT, income tax, invoicing. If the user is employed, note that business income can change their tax and social-insurance position and that this needs confirming.
- Terms and privacy: terms of service, refund policy, privacy policy, handling of personal data.
- Operations: support channel, incident response, backups, and conflict with day-job hours.
- Dependencies: platform policies, any single API or supplier relied on, and the fallback.

Base each line on what you found for the user's country and sector. State facts with sources; for anything that is a legal or tax judgment, say what needs confirming and with whom instead of deciding it.

**Risks** — the three to five that matter, each with likelihood, impact, and a response: what reduces it ahead of time and what to do if it happens. Include the opportunity cost when the user has other candidate ideas.

## 6. Building the report

The final output of a full review is a **single HTML report file**. If the user wants a PDF, convert the same HTML and deliver both. A quick screen is answered in chat and becomes a report only if the user asks.

Write the report after the research and scoring are finished. Opening the template first pulls the thinking toward filling boxes, and the content comes out thin.

**Writing it**
1. Read the template for the report language from this skill's folder: `assets/report-template.en.html` or `assets/report-template.ko.html`. Keep its structure and styling, and replace only the bracketed text and sample rows. Set the `<body>` class (`v-go` / `v-cond` / `v-nogo`) and the stamp text to match the verdict, and add `weak` to rows scoring 2 or below so the weak links show at a glance. Do not change colors, typefaces or section order. Details are in the comment at the top of the template. For a language with no template, start from the English one and translate the labels.
2. If the template files are not available, build the same layout yourself, keeping to this:
   - A self-contained file with no external CSS, JS, fonts or images, so it survives offline use, PDF conversion and sharing.
   - Print CSS for A4 (`@page`, `break-inside: avoid` on table rows and blocks, background colors kept in print).
   - A font stack that covers the report language (for Korean: Pretendard, Apple SD Gothic Neo, Noto Sans KR, Malgun Gothic).
   - Dark ink on white, tables without vertical rules, color only for the verdict (green, amber, red) and for scores of 2 or below. The verdict stamp beside the title is the only loud element. No cards, shadows or gradients.
3. The section order is fixed, with the conclusion first.
   1. Verdict: Go / Conditional / No-go, one paragraph of reasoning, the strongest evidence, the biggest risk
   2. Scorecard: the 12 criteria with score, evidence and grade
   3. Competitive landscape: competitor table and a judgment on the gap
   4. Market size: bottom-up formula with three cases, plus analyst figures for reference
   5. Profitability: price hypothesis, customers needed, costs, break-even, startup and fixed cost, maximum loss, the twelve-month view and sensitivity
   6. Riskiest assumptions: three, each with the cheapest fast test (1 to 2 weeks, without code if possible) and pass and stop numbers
   7. Execution plan: first version scope, 90-day plan, first customers, metrics
   8. Operating readiness: the checklist with status and who to confirm with
   9. Risks: likelihood, impact, response
   10. Kill criteria: in the form "if X has not happened within N weeks, stop"
   11. Sources: numbered, linked from the text by superscript, with URL and date checked
4. Do not delete a section that does not apply: write "not applicable" and why. Leave what you could not find as "could not verify". Filling a gap with a plausible-looking number destroys trust in the whole report.
5. Name the file `business-review-<item-slug>-<YYYYMMDD>.html`, adding `-en` or `-ko` when producing both languages.

**Converting to PDF**
- Run `python scripts/render_pdf.py <report.html> [<report.pdf>]`. It tries Playwright, then an installed Chrome, then WeasyPrint.
- Without the script, use headless Chromium print-to-pdf with background printing on and A4 paper.
- Afterwards open the first page as an image and check that the text renders and no table is cut off. On Linux without CJK fonts, Korean comes out as empty boxes: install Noto Sans CJK and convert again.

**Delivering it**
- If the environment can publish a page (an artifact) and the user did not ask for a file, publish it. Otherwise deliver the HTML and PDF files.
- In chat, give the verdict, the reason, and the riskiest assumption in two or three sentences. Do not retell the report.

## 7. Comparing several items

With two or more items, screen each and put them side by side in one table (verdict, main strength, fatal weakness, time to first version, likelihood of meeting the goal). Give a ranking with reasons and offer a full review of the top one or two only. If the items share assets (code, audience, reputation), note the synergy. If a comparison report is requested, use the same template with one scorecard column per item.

## 8. Stance

- Hold an item the user has already decided to pursue to the same standard. Do not soften a weakness because the decision is made.
- Be specific when critical. Not "competition is fierce" but "Company A offers the same feature on its free plan and has 12k stars".
- When pointing out a weakness, offer a variant that gets around it where you can. The aim is to find a shape that works, not to fail the idea.
- Final calls on investment, law and tax belong to the user and the relevant professional. Provide facts and options, and mark what needs confirming.
