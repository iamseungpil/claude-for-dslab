# PDF Verification Reference

## Overview

The `scripts/verify_hwpx.py` script provides two capabilities:
1. **PDF rendering**: Approximates the HWPX layout as a PDF for visual inspection
2. **Critic analysis**: Programmatic checks for common formatting issues

## Script API

### Command-line usage

```bash
# Basic verification (generates PDF + prints any critical issues)
python scripts/verify_hwpx.py <input> [output.pdf]

# With full critic report
python scripts/verify_hwpx.py <input> --critic

# Custom section file
python scripts/verify_hwpx.py <input> --section section1.xml
```

`<input>` can be either:
- An unpacked directory (e.g., `unpacked/`)
- A `.hwpx` file (auto-unpacks to temp dir)

### Python API

```python
from scripts.verify_hwpx import parse_section_xml, generate_verification_pdf, run_critic

# Parse
parsed = parse_section_xml('unpacked/Contents/section0.xml')

# Critic check
issues = run_critic(parsed)
for issue in issues:
    print(f"[{issue['severity']}] {issue['type']}: {issue['message']}")

# Generate PDF
generate_verification_pdf(parsed, 'check.pdf')
```

## Critic Checks

| Check | Severity | Trigger |
|-------|----------|---------|
| `PAGE_OVERFLOW` | CRITICAL | Sum of row heights > usable page height |
| `TIGHT_FIT` | WARNING | Sum of row heights > 95% of usable page height |
| `EMPTY_CELL` | WARNING | Cell has no text in any paragraph |
| `HEIGHT_MISMATCH` | WARNING | Table `<hp:sz>` height differs from row sum by >5000 |

## The Linesegarray Problem

`<hp:linesegarray>` is a layout cache that tells the Hancom renderer exactly where to place each character. When you edit text but leave the old linesegarray, the renderer uses stale positions — causing characters to overlap, appear in wrong locations, or get garbled.

**The safest fix**: Remove ALL `<hp:linesegarray>` elements from the document. Hancom Office recalculates them when opening the file. This is always safe and eliminates the entire class of layout cache bugs.

```python
import re
with open('section0.xml', 'r') as f:
    xml = f.read()
xml = re.sub(r'\s*<hp:linesegarray>.*?</hp:linesegarray>', '', xml, flags=re.DOTALL)
with open('section0.xml', 'w') as f:
    f.write(xml)
```

## Page Layout Math

### A4 page (standard Korean documents)
```
Width:  59528 HWPUNIT (≈ 210mm)
Height: 84188 HWPUNIT (≈ 297mm)

Standard margins:
  Top:    5668 (≈ 20mm)
  Bottom: 4252 (≈ 15mm)
  Left:   8504 (≈ 30mm)
  Right:  8504 (≈ 30mm)

Usable content width:  59528 - 8504 - 8504 = 42520
Usable content height: 84188 - 5668 - 4252  = 74268
```

### Calculating max cell heights

For a typical form with header rows + content + signature:
```
Fixed rows (header/info/signature): sum their heights
Pre-table text: ~3000-4000 units
Safety padding: ~3000 units

Max content cell height = 74268 - fixed_rows - pre_table - padding
```

### Unit conversions
```
1 HWPUNIT = 1/7200 inch
1 mm ≈ 283.5 HWPUNIT
1 cm ≈ 2835 HWPUNIT
1 pt ≈ 100 HWPUNIT
```

## Iteration Strategy

When the critic finds issues, fix them in this priority order:

1. **CRITICAL issues first** (PAGE_OVERFLOW) — the document won't display correctly
2. **HEIGHT_MISMATCH** — update `<hp:sz>` to match row heights
3. **Remove stale linesegarray** — prevents font/character issues
4. **EMPTY_CELL warnings** — fill required fields

After each fix, repack and re-verify. Usually 2-3 iterations are enough to get a clean result.
