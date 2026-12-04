# STATUS

## What Was Built

**Free Demand Letter Kit** — a fillable, printable, no-account toolkit for consumers writing demand letters. Created by Asdale Dynamics, LLC.

### Contents

| File | Type | Purpose |
|------|------|---------|
| `templates/refund-demand-letter.md` | Markdown template | Refund demand for defective products, services not rendered, wrong items |
| `templates/warranty-demand-letter.md` | Markdown template | Warranty claim for repair/replacement/refund under express/implied warranty |
| `templates/noisy-neighbor-demand-letter.md` | Markdown template | Noise nuisance notice for neighbors, lease/HOA violations, municipal code |
| `templates/delivery-log.md` | Markdown log | Track certified mail, email, hand delivery, and posting |
| `refund-demand-letter.html` | Printable HTML | Print-ready refund letter |
| `warranty-demand-letter.html` | Printable HTML | Print-ready warranty letter |
| `noisy-neighbor-demand-letter.html` | Printable HTML | Print-ready noise letter |
| `delivery-log.html` | Printable HTML | Print-ready delivery log |
| `how-to-write-demand-letters.md` | Guide | Step-by-step guide to writing effective demand letters |
| `how-to-write-demand-letters.html` | Guide HTML | Print-ready guide |
| `style.css` | Stylesheet | Print styling for HTML output |
| `README.md` | Documentation | Project overview, usage, legal disclaimer, credit |
| `LICENSE` | License | MIT License |
| `idea.md` | Product brief | Quality-gate evaluation |
| `test_demand_letter_kit.py` | Test suite | 16 automated pytest checks |

### Project Structure

```
free-demand-letter-kit/
├── LICENSE
├── README.md
├── STATUS.md
├── idea.md
├── style.css
├── test_demand_letter_kit.py
├── refund-demand-letter.html
├── warranty-demand-letter.html
├── noisy-neighbor-demand-letter.html
├── delivery-log.html
├── how-to-write-demand-letters.html
├── guides/
│   └── how-to-write-demand-letters.md
└── templates/
    ├── refund-demand-letter.md
    ├── warranty-demand-letter.md
    ├── noisy-neighbor-demand-letter.md
    └── delivery-log.md
```

## How to Run / Use It

### Prerequisites
- Python 3 + pytest (for tests)
- Pandoc (optional, for HTML/PDF conversion)

### Run Tests
```bash
cd free-demand-letter-kit
python3 -m pytest test_demand_letter_kit.py -v
```

### Use a Template
```bash
# Open a Markdown template
code templates/refund-demand-letter.md

# Or view in terminal
cat templates/refund-demand-letter.md
```

### Convert to Printable HTML
```bash
# Install pandoc if needed
# macOS: brew install pandoc
# Ubuntu/Debian: sudo apt install pandoc

# Convert all templates
for f in templates/*.md; do
  base=$(basename "$f" .md)
  pandoc "$f" -o "${base}.html" --css=style.css
done

# Convert guide
pandoc guides/how-to-write-demand-letters.md -o how-to-write-demand-letters.html --css=style.css
```

### Print to PDF
Open any `.html` file in a browser and use Print → Save as PDF.  
Or via pandoc (requires LaTeX): `pandoc templates/refund-demand-letter.md -o refund-demand-letter.pdf`

### Fill-In Workflow
1. Open the template (Markdown or HTML)
2. Replace every `[BRACKETED PLACEHOLDER]` with your details
3. Check the Applicable Law section — update state/city references
4. Attach supporting documents (receipts, photos, warranties, noise log)
5. Sign and date
6. Deliver via certified mail with return receipt
7. Log the delivery in `delivery-log.md`

## Verification Results

**Test suite: 16/16 passed**

| Test | Result |
|------|--------|
| All required files exist | Pass |
| LICENSE copyright line exact: "Copyright (c) 2026 Asdale Dynamics, LLC" | Pass |
| LICENSE is MIT | Pass |
| README has Usage section | Pass |
| README has copy-paste commands | Pass |
| README credits Asdale Dynamics, LLC | Pass |
| All templates credit Asdale Dynamics, LLC | Pass |
| All templates have disclaimer (not legal advice) | Pass |
| No stub/TODO/placeholder markers (>3 limit) | Pass |
| Word count across docs >= 3000 | Pass (5,351 words) |
| HTML versions exist for all templates | Pass |
| All templates have delivery log section | Pass |
| All templates have fillable placeholders | Pass |
| style.css exists | Pass |
| Guide exists in guides/ directory | Pass |
| HTML files are standalone documents | Pass |

**HTML conversion:** All 5 Markdown documents converted to standalone HTML with print CSS successfully.

**Word count:** 5,351 words across all markdown documentation (README, idea.md, 4 templates, guide).

## Known Gaps

- HTML files were generated with pandoc at build time; if templates are edited, HTML must be regenerated manually via the pandoc commands in README.
- No PDF versions are pre-built; users generate via browser print or pandoc + LaTeX.
- State-specific statutes are left as `[YOUR STATE]` placeholders for users to fill in based on their jurisdiction.
- No build/CI pipeline (no `.github/workflows`), per project requirements.
- Not tested on Windows; paths use forward slashes which work cross-platform.

## License

MIT License — Copyright (c) 2026 Asdale Dynamics, LLC

**Credit:** Asdale Dynamics, LLC — beginner-friendly AI education, books, and practical tools.