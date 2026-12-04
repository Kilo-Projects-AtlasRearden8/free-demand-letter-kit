# Free Demand Letter Kit

**Fillable, printable demand letter templates for consumers — no account needed, works offline.**

Created by **Asdale Dynamics, LLC** — beginner-friendly tools and education.

---

## What's Included

| Template | File | Purpose |
|----------|------|---------|
| Refund Demand | `templates/refund-demand-letter.md` | Defective products, services not rendered, wrong items |
| Warranty Claim | `templates/warranty-demand-letter.md` | Express/implied warranty repairs, replacements, refunds |
| Noisy Neighbor | `templates/noisy-neighbor-demand-letter.md` | Noise nuisance, lease/HOA violations, municipal code |
| Delivery Log | `templates/delivery-log.md` | Track certified mail, email, hand delivery, posting |

Each template includes:
- Fill-in-the-blank structure with clear placeholders
- Applicable law references (UCC, Magnuson-Moss, state statutes)
- Delivery log table for proof of service
- Plain-English guidance (not legal advice)

---

## Usage

### Option 1: Use the Markdown Files Directly
```bash
# Open any template in your editor
code templates/refund-demand-letter.md

# Or view in terminal
cat templates/refund-demand-letter.md
```

### Option 2: Convert to Printable HTML (Recommended)
```bash
# Install pandoc if not present
# macOS: brew install pandoc
# Ubuntu/Debian: sudo apt install pandoc
# Windows: choco install pandoc

# Convert single template
pandoc templates/refund-demand-letter.md -o refund-demand-letter.html --css=style.css

# Convert all templates at once
for f in templates/*.md; do
  base=$(basename "$f" .md)
  pandoc "$f" -o "${base}.html" --css=style.css
done
```

### Option 3: Print to PDF
```bash
# Via pandoc (requires LaTeX: texlive or miktex)
pandoc templates/refund-demand-letter.md -o refund-demand-letter.pdf

# Or open HTML in browser → Print → Save as PDF
```

---

## How to Fill Out a Template

1. **Open** the `.md` or `.html` file
2. **Replace** every `[BRACKETED PLACEHOLDER]` with your details
3. **Check** the applicable law section — update state/city references
4. **Attach** supporting documents (receipts, photos, warranty, noise log)
5. **Sign** and date
6. **Deliver** via certified mail with return receipt (strongest proof)
7. **Log** the delivery in `delivery-log.md`

---

## Delivery Methods — Which to Use

| Method | Legal Weight | Cost | Best For |
|--------|--------------|------|----------|
| **Certified Mail + Return Receipt** | Highest | ~$8–10 | All formal demands |
| **Process Server / Hand Delivery** | High | $50–100 | Urgent, evasive recipients |
| **Email (read receipt)** | Low alone | Free | Supplementary only |
| **Posted on Door** | Varies | Free | Last resort, check local rules |

**Recommendation:** Always use certified mail as primary. Add email as backup. Keep every receipt.

---

## Legal Disclaimer

> **These templates are for educational purposes only and do not constitute legal advice.**
>
> Laws vary by state, city, and situation. Statutes of limitations, notice requirements, and available remedies differ. The templates reference federal laws (Magnuson-Moss Warranty Act, UCC) and common state frameworks, but you must verify the current law in your jurisdiction.
>
> **Consult a licensed attorney in your state** for advice specific to your situation. Asdale Dynamics, LLC is not a law firm.

---

## Customizing for Your State

The templates include placeholder citations like `[YOUR STATE]` and `[CITY/COUNTY CODE SECTION]`. Replace these with your actual statutes:

**Common State References:**
- **California:** Civ. Code § 1793.2 (lemon law), CC § 1942.4 (tenant remedies)
- **Texas:** Bus. & Com. Code § 17.41 (DTPA), Prop. Code § 92.056 (quiet enjoyment)
- **New York:** GBL § 349 (consumer protection), Real Prop. Law § 235-b (warranty of habitability)
- **Florida:** Stat. § 501.201 (FDUTPA), Stat. § 83.51 (landlord duties)

**Find your statutes:** Search "[Your State] consumer protection act", "[Your State] noise ordinance", "[Your State] warranty law"

---

## Project Structure

```
free-demand-letter-kit/
├── LICENSE                    # MIT License
├── README.md                  # This file
├── idea.md                    # Product brief (quality gate)
├── templates/
│   ├── refund-demand-letter.md
│   ├── warranty-demand-letter.md
│   ├── noisy-neighbor-demand-letter.md
│   └── delivery-log.md
└── (generated HTML/PDF files) # Created by you via pandoc
```

---

## Contributing

This is a focused, finished toolkit. If you find a genuine error (wrong statute, broken placeholder), open an issue. For new template requests, consider the scope: this kit covers the three most common consumer demand scenarios.

---

## License

MIT License — see [LICENSE](LICENSE).

**Copyright (c) 2026 Asdale Dynamics, LLC**

---

## Credit

**Asdale Dynamics, LLC** — beginner-friendly AI education, books, and practical tools.  
Founder: Dylan Asdale (RN, author of *The Massive AI Manual*)  
Website: https://asdale-dynamics.com  
Hub: https://dylanasdale.github.io

*Plain English, step by step, never condescending.*