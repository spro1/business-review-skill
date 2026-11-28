<div align="center">

# business-review

**An investment-committee review of your business idea, as a Claude skill.**

Researches the market, scores the idea on 12 criteria, gives a Go / Conditional / No-go verdict,<br>
and writes a clean HTML or PDF report. In English or Korean.

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-blue.svg)
![Languages](https://img.shields.io/badge/report-English%20%7C%20한국어-lightgrey.svg)

**English** | [한국어](README.ko.md)

<img src="docs/preview-en.png" alt="Example report" width="720">

</div>

## Why

Most idea feedback is encouragement. This skill does the opposite job: it looks for the wrong assumptions before you spend time and money on them.

- **Searches, does not recall.** Competitors, prices and demand signals are looked up at review time, with sources and dates in the report.
- **Judges by the weakest link.** A high average does not rescue an idea with no evidence of demand or no path to the first customers.
- **Separates fact from assumption.** Every score carries a grade: Fact, Estimate or Assumption.
- **Calibrates to your goal.** A side project aiming for $1,000 a month is not held to a venture-scale market test.
- **Goes past the verdict.** The report includes a 90-day plan, an operating-readiness checklist and kill criteria.

## What you get

A single self-contained HTML file (no external assets), optionally converted to an A4 PDF.

| # | Section | Contents |
|---|---|---|
| 1 | Verdict | Go / Conditional / No-go, the reasoning, strongest evidence, biggest risk |
| 2 | Scorecard | 12 criteria scored 1 to 5, each with evidence and an evidence grade |
| 3 | Competitive landscape | Direct, indirect, free alternatives and the status quo |
| 4 | Market size | Bottom-up formula with conservative, base and optimistic cases |
| 5 | Profitability | Price hypothesis, break-even, startup and fixed cost, 12-month view, sensitivity |
| 6 | Riskiest assumptions | Three assumptions, each with a 1 to 2 week test and pass / stop numbers |
| 7 | Execution plan | First version scope, 90-day plan, first customers, metrics |
| 8 | Operating readiness | Entity, employment and IP, payments and tax, terms, operations, dependencies |
| 9 | Risks | Likelihood, impact, response |
| 10 | Kill criteria | "If X has not happened within N weeks, stop" |
| 11 | Sources | Numbered, with URL and date checked |

**The 12 criteria:** problem, customer, market size and growth, timing, competition and differentiation, defensibility, revenue model, unit economics, distribution, execution fit, legal and constraints, risk and downside.

## Example report

A full review of a common side-business idea in Korea: opening an unmanned ice cream discount store while employed. The verdict is No-go for a new store, with a takeover variant that could work.

- English: [PDF](examples/business-review-unmanned-ice-cream-store-20261129-en.pdf) · [HTML](examples/business-review-unmanned-ice-cream-store-20261129-en.html)
- Korean: [PDF](examples/business-review-unmanned-ice-cream-store-20261129-ko.pdf) · [HTML](examples/business-review-unmanned-ice-cream-store-20261129-ko.html)

The goal and capital in the example were assumed for illustration; the market data comes from the sources listed at the end of the report, checked on 2026-11-29.

## Install

### Claude Code (plugin, recommended)

Inside a Claude Code session:

```
/plugin install business-review --marketplace spro1/business-review-skill
```

That one line needs Claude Code 2.1.275 or later. On earlier versions, or from your shell, use two steps:

```bash
claude plugin marketplace add spro1/business-review-skill
claude plugin install business-review@business-review-skill
```

Update later with `claude plugin marketplace update business-review-skill`.

### Claude Code (manual copy)

```bash
git clone https://github.com/spro1/business-review-skill.git
mkdir -p ~/.claude/skills
cp -r business-review-skill/business-review ~/.claude/skills/
```

To install for one project only, copy the folder to `<project>/.claude/skills/` instead.

### Claude app

Compress the `business-review` folder into a zip file and upload it as a skill.

### Requirements

- Web search enabled. The review depends on current market data.
- For PDF output, one of the following:

```bash
pip install playwright && playwright install chromium
# or
pip install weasyprint
```

## Usage

Describe the idea in plain language. The skill triggers on its own; you do not need to name it.

**Full review of one idea**

```
I want to sell a tool that sets up a local Kubernetes exam practice environment.
Goal is side income while employed, about 10 hours a week. Review it and give me a PDF.
```

**Quick screen of several ideas**

```
Which of these three is the best bet for a solo developer?
(1) ... (2) ... (3) ...
```

**In Korean**

```
이 아이템 사업성 검토해서 보고서로 뽑아줘: ...
```

**Both languages from one review**

```
Review this idea and give me the report in both English and Korean.
```

The skill asks for four things if you have not said them: the item, your goal, your resources (including the country you operate from), and how deep to go. If you are not around to answer, it proceeds on stated assumptions and records them in the report.

### Converting a report to PDF yourself

```bash
python business-review/scripts/render_pdf.py report.html report.pdf
```

On Linux, install a CJK font for Korean reports: `apt install fonts-noto-cjk`.

## How it works

1. **Settle the brief.** Item, goal, resources, depth.
2. **Research.** Competitors and substitutes, evidence of demand, market size, price benchmarks, operating requirements.
3. **Score.** 12 criteria, each with evidence graded Fact / Estimate / Assumption.
4. **Decide.** Verdict by weakest link, not by average.
5. **Plan.** 12-month numbers, 90-day plan, readiness checklist, risks, kill criteria.
6. **Report.** Fill the HTML template, convert to PDF if asked.

It adjusts for solo side businesses, open-source projects, two-sided platforms and investment-seeking startups.

## Repository layout

```
.claude-plugin/marketplace.json      # lets Claude Code install this repo as a plugin
examples/                            # example reports (ko/en, HTML and PDF)
business-review/
├── SKILL.md                         # the skill
├── assets/
│   ├── report-template.en.html      # English report template
│   └── report-template.ko.html      # Korean report template
└── scripts/
    └── render_pdf.py                # HTML to A4 PDF
```

## Customizing

- **Criteria and verdict rules** live in `SKILL.md`, sections 3 and 4.
- **Report design** lives in the two templates. Colors are CSS variables at the top of each file.
- **Another language:** copy `report-template.en.html`, translate the labels, and add it to the Language section of `SKILL.md`.

## Limitations

- The report is a review based on public sources. It is not investment, legal or tax advice.
- Market figures reflect the day of the review. Anything that could not be found is marked "could not verify".
- Registration, tax and employment rules differ by country. The skill looks them up and flags what a professional should confirm; it does not decide them.

## Contributing

Issues and pull requests are welcome, especially new report languages and country-specific readiness checks.

## License

[MIT](LICENSE)
