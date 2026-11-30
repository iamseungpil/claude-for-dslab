---
name: hwpx
description: "Comprehensive HWPX (Korean Hancom Office) document creation, editing, and analysis. When Claude needs to work with Korean word processor documents (.hwpx files) for: (1) Reading and extracting content, (2) Creating new documents, (3) Modifying or editing content, (4) Extracting tables to CSV, (5) Modifying tables or table cells, or any other HWPX document tasks. MANDATORY TRIGGERS: hwpx, hwp, 한글, 한컴, Hancom, Korean document"
---

# HWPX creation, editing, and analysis

## Overview

A .hwpx file is a ZIP archive containing XML files, based on the OWPML (Open Word-Processor Markup Language) standard (KS X 6101).

## Quick Reference

| Task | Approach |
|------|----------|
| Read/analyze content | `hwpxjs` or unpack for raw XML |
| Create new document | Use `hwpxjs` - see Creating New Documents below |
| Edit existing document | Unpack → edit XML → repack - see Editing Existing Documents below |
| **Insert images** | **Use lxml with complete hp:pic structure** - see [references/image-insertion.md](references/image-insertion.md) |
| **Verify after editing** | **PDF critic loop** - see PDF Verification Critic Loop below |

### Converting .hwp to .hwpx

Legacy `.hwp` files must be converted before editing:

```bash
# Using hwpxjs CLI (pure TypeScript, no external dependencies)
npx hwpxjs convert:hwp document.hwp output.hwpx

# Or using LibreOffice as fallback
python scripts/office/soffice.py --headless --convert-to hwpx document.hwp
```

### Reading Content

```bash
# Text extraction via CLI
npx hwpxjs txt document.hwpx

# HTML conversion (includes images/styles)
npx hwpxjs html document.hwpx > output.html

# Raw XML access
python scripts/unpack.py document.hwpx unpacked/
```

### Converting to Images

```bash
python scripts/office/soffice.py --headless --convert-to pdf document.hwpx
pdftoppm -jpeg -r 150 document.pdf page
```

---

## Creating New Documents

Generate .hwpx files with JavaScript. Install: `npm install @ssabrojs/hwpxjs`

### Setup
```javascript
const { HwpxWriter, HwpxReader } = require("@ssabrojs/hwpxjs");
const fs = require("fs");

// Create document from plain text
const writer = new HwpxWriter();
const content = `문서 제목

첫 번째 문단입니다.
두 번째 문단입니다.`;

const buffer = await writer.createFromPlainText(content);
fs.writeFileSync("output.hwpx", buffer);
```

### Reading Documents

```javascript
const { HwpxReader } = require("@ssabrojs/hwpxjs");
const fs = require("fs");

const reader = new HwpxReader();
const fileBuffer = fs.readFileSync("document.hwpx");
await reader.loadFromArrayBuffer(fileBuffer.buffer);

// Extract text
const text = await reader.extractText();
console.log(text);

// Get document info
const info = await reader.getDocumentInfo();
console.log(info);

// List images
const images = await reader.listImages();
console.log(images);
// [{ binPath: "BinData/0.jpg", width: 200, height: 150, format: "jpg" }]
```

### HTML Conversion

```javascript
// Basic HTML conversion
const html = await reader.extractHtml();

// With all options
const fullHtml = await reader.extractHtml({
  paragraphTag: "p",
  tableClassName: "hwpx-table",
  renderImages: true,       // Include images
  renderTables: true,       // Include tables
  renderStyles: true,       // Apply styles (bold, italic, color)
  embedImages: true,        // Base64 embed images
  tableHeaderFirstRow: true // First row as <th>
});
```

### HWP to HWPX Conversion

```javascript
const { HwpConverter } = require("@ssabrojs/hwpxjs");

const converter = new HwpConverter({ verbose: true });

// Check availability
if (converter.isAvailable()) {
  // Convert HWP to HWPX
  const result = await converter.convertHwpToHwpx("input.hwp", "output.hwpx");
  if (result.success) {
    console.log(`Converted: ${result.processingTime}ms`);
  }

  // Or extract text only
  const text = await converter.convertHwpToText("input.hwp");
}
```

### Template Processing

```javascript
// hwpxjs supports {{key}} template replacement
const reader = new HwpxReader();
await reader.loadFromArrayBuffer(templateBuffer);

// Apply template replacements
const html = await reader.extractHtml();
const result = html
  .replace(/\{\{name\}\}/g, "홍길동")
  .replace(/\{\{date\}\}/g, "2025-01-01");
```

### Critical Rules for hwpxjs

- **createFromPlainText returns Buffer** - save with `fs.writeFileSync(path, buffer)`
- **loadFromArrayBuffer for reading** - pass `fileBuffer.buffer` not `fileBuffer`
- **Text-only creation** - for tables/images, use XML editing approach below
- **HwpConverter for HWP files** - pure TypeScript, no LibreOffice needed
- **extractHtml for rich content** - includes styles, tables, images

---

## Editing Existing Documents

**Follow all 3 steps in order.**

### Step 1: Unpack
```bash
python scripts/unpack.py document.hwpx unpacked/
```

### Step 2: Edit XML

Edit files in `unpacked/Contents/`. See XML Reference below for patterns.

**Use the Edit tool directly for string replacement. Do not write Python scripts.** Scripts introduce unnecessary complexity. The Edit tool shows exactly what is being replaced.

**CRITICAL: Remove `<hp:linesegarray>` when modifying text.** This element contains cached layout data. Leaving stale linesegarray causes character overlap:

```xml
<!-- BEFORE: paragraph with stale layout cache -->
<hp:p id="0" paraPrIDRef="0" styleIDRef="0">
  <hp:run charPrIDRef="19">
    <hp:t>Original text</hp:t>
  </hp:run>
  <hp:linesegarray>
    <hp:lineseg textpos="0" vertpos="0" vertsize="1000" horzsize="5000" .../>
  </hp:linesegarray>
</hp:p>

<!-- AFTER: remove linesegarray entirely -->
<hp:p id="0" paraPrIDRef="0" styleIDRef="0">
  <hp:run charPrIDRef="19">
    <hp:t>New longer text that exceeds original width</hp:t>
  </hp:run>
</hp:p>
```

**Note**: Multiple `<hp:run>` elements share one `<hp:linesegarray>`. Remove it when editing ANY run in the paragraph.

### Step 3: Pack
```bash
python scripts/pack.py unpacked/ output.hwpx
```

### Common Pitfalls

- **Character overlap after edit**: Remove `<hp:linesegarray>` from the edited `<hp:p>`. Multiple `<hp:run>` elements share one linesegarray—remove it when editing ANY run.
- **Wrong table cell modified**: Include `<hp:cellAddr>` in search pattern. **CRITICAL: `<hp:cellAddr>` appears AFTER cell content, not before.** Use `grep -B20 'colAddr="2" rowAddr="0"' section0.xml`.
- **Preserve `charPrIDRef`**: Don't change charPrIDRef when editing text—it references font/size/style in header.xml.
- **File corruption from string replacement**: Use lxml for structural changes (inserting elements). String replacement breaks XML parent-child relationships.
- **Page overflow from text replacement**: Replacing blanks/spaces with text can cause content overflow and page breaks. Solutions: (1) Keep replacement text similar in length to original spaces, (2) Preserve charPrIDRef for underlined fields to maintain underline style, (3) Reduce unnecessary whitespace proportionally, (4) Cell/margin adjustments may be needed.
- **Image size too large (e.g., 635mm)**: HWP unit calculation error. 1 HWP unit = 1/7200 inch, so **1mm ≈ 283.5 HWP units**.
  - ❌ Wrong: `width="180000"` → 635mm (too large!)
  - ✅ Correct: `width="3400"` → ~12mm (signature size)
  - Formula: `mm × (7200 ÷ 25.4) = HWP units`

---

## XML Reference

### Key Elements

| Element | Purpose |
|---------|---------|
| `<hp:p>` | Paragraph |
| `<hp:run>` | Text run with formatting |
| `<hp:t>` | Text content |
| `<hp:tbl>` | Table |
| `<hp:tc>` | Table cell |
| `<hp:cellAddr>` | Cell position (AFTER content) |
| `<hp:pic>` | Image |
| `<hp:linesegarray>` | Layout cache (remove when editing) |

### Paragraph Structure

```xml
<hp:p id="0" paraPrIDRef="0" styleIDRef="0" pageBreak="0">
  <hp:run charPrIDRef="0">
    <hp:t>Text content</hp:t>
  </hp:run>
  <hp:linesegarray>  <!-- Remove this when editing text -->
    <hp:lineseg textpos="0" vertpos="0" vertsize="1000" .../>
  </hp:linesegarray>
</hp:p>
```

### Table Cell Structure

```xml
<hp:tc borderFillIDRef="5">
  <hp:subList textDirection="HORIZONTAL" vertAlign="CENTER">
    <hp:p paraPrIDRef="20">
      <hp:run charPrIDRef="19">
        <hp:t>Cell content</hp:t>
      </hp:run>
    </hp:p>
  </hp:subList>
  <hp:cellAddr colAddr="0" rowAddr="0"/>  <!-- Position identifier -->
  <hp:cellSpan colSpan="1" rowSpan="1"/>
  <hp:cellSz width="5136" height="4179"/>
</hp:tc>
```

### Images

**⚠️ CRITICAL: Image insertion requires ALL 15 child elements in hp:pic. Missing elements cause crashes!**

See [references/image-insertion.md](references/image-insertion.md) for the **complete required structure**.

**Quick checklist for image insertion:**

1. Copy image file to `BinData/`
2. Add to manifest `Contents/content.hpf`:
```xml
<opf:item id="image1" href="BinData/image1.png" media-type="image/png" isEmbeded="1"/>
```
3. Insert complete `<hp:pic>` with ALL 15 elements (use lxml, not string replacement)

**Minimum required hp:pic elements** (in order):
1. `hp:offset` 2. `hp:orgSz` 3. `hp:curSz` 4. `hp:flip` 5. `hp:rotationInfo`
6. `hp:renderingInfo` 7. `hc:img` 8. `hp:imgRect` 9. **`hp:imgClip`** ⚠️
10. `hp:inMargin` 11. **`hp:imgDim`** ⚠️ 12. **`hp:effects`** ⚠️
13. `hp:sz` 14. `hp:pos` 15. `hp:outMargin`

**Size units:** HWP uses 1/7200 inch units. **1mm ≈ 283.5 units** (7200 ÷ 25.4)

### Page Break

```xml
<hp:p pageBreak="1" ...>  <!-- pageBreak="1" inserts break before paragraph -->
```

### Differences from DOCX

| Aspect | HWPX | DOCX |
|--------|------|------|
| Text element | `<hp:t>` | `<w:t>` |
| Paragraph | `<hp:p>` | `<w:p>` |
| Run | `<hp:run>` | `<w:r>` |
| Layout cache | `<hp:linesegarray>` | None |
| Content location | `Contents/section*.xml` | `word/document.xml` |
| Cell identifier | `<hp:cellAddr>` after content | implicit order |

**Key difference**: HWPX stores layout cache in linesegarray; DOCX doesn't. This is why editing HWPX requires removing linesegarray.

For detailed XML structures (headers/footers, lists/numbering, paragraph formatting), see [references/xml-reference.md](references/xml-reference.md).

---

## PDF Verification Critic Loop

After editing an HWPX file, it's easy to introduce formatting problems that only show up when the document is actually opened — page overflow, garbled fonts from stale layout cache, or content spilling outside cells. Since LibreOffice can't reliably open HWPX files, use the built-in `verify_hwpx.py` script to generate an approximate PDF rendering and catch these issues before the user opens it.

### When to use this

Use the verification loop whenever you've made non-trivial edits to an HWPX — especially if you've changed cell content, adjusted cell heights, or modified table structure. A simple text replacement in one cell probably doesn't need it, but filling a form template or adding paragraphs of content definitely does.

### The Loop

```
1. Edit XML (unpack → edit → pack)
2. Run verify_hwpx.py to generate PDF + critic report
3. View the PDF and read the critic output
4. If issues found → fix and go back to step 1
5. If clean → save final file
```

### Running verification

```bash
# From unpacked directory (during editing)
python scripts/verify_hwpx.py unpacked_dir/ verification.pdf --critic

# From packed .hwpx file (final check)
python scripts/verify_hwpx.py output.hwpx verification.pdf --critic
```

The script does two things:
1. **Generates a PDF** that approximates the HWPX layout using reportlab (auto-installs if needed, auto-downloads NanumGothic Korean font)
2. **Runs critic analysis** that checks for common problems:
   - `PAGE_OVERFLOW`: Cell heights sum exceeds usable page height
   - `TIGHT_FIT`: Content uses >95% of page, risky
   - `EMPTY_CELL`: Required field appears unfilled
   - `HEIGHT_MISMATCH`: Table declared height doesn't match actual row heights

### Common fixes the loop catches

| Issue | Cause | Fix |
|-------|-------|-----|
| Page overflow | Content cell height too large after edit | Reduce `<hp:cellSz height>`. Calculate: usable_height - sum_of_other_rows |
| Font garbling / character overlap | Stale `<hp:linesegarray>` after text edit | Remove ALL linesegarray from modified paragraphs (or entire file — Hancom recalculates on open) |
| Table height mismatch | Changed cell height but not table's `<hp:sz>` | Update `<hp:sz height>` to match sum of row heights + padding (~3000) |
| Content cut off in cell | Cell height too small for new content | Increase `<hp:cellSz height>` while keeping total under page limit |

### Page height calculation

This is the key formula for preventing page overflow:

```
Page dimensions (A4): width=59528, height=84188
Standard margins: top=5668, bottom=4252
Usable content height = 84188 - 5668 - 4252 = 74268

Pre-table text takes ~3000-4000 units
→ Max safe table height ≈ 70000

To calculate max content cell height:
max_content_height = 70000 - sum(all_other_row_heights) - padding(~3000)
```

### Example: Full critic loop

```bash
# Step 1: After editing, pack and verify
python scripts/pack.py unpacked/ output.hwpx --force
python scripts/verify_hwpx.py unpacked/ check.pdf --critic

# Step 2: Read the critic output
# [CRITICAL] PAGE_OVERFLOW: Table row heights sum (78816) exceeds usable page height (74268)
#   Fix: Reduce content cell height. Max safe total: ~70554

# Step 3: Fix the issue (reduce content cell height)
# Edit unpacked/Contents/section0.xml: change cellSz height

# Step 4: Repack and verify again
python scripts/pack.py unpacked/ output.hwpx --force
python scripts/verify_hwpx.py unpacked/ check_v2.pdf --critic
# No issues found → done!
```

### PDF limitations

The verification PDF is an approximation — it uses NanumGothic instead of the document's actual fonts, and reportlab can't render some special characters (like ☑). The goal is to catch structural/layout issues, not produce a pixel-perfect replica. If the PDF looks reasonable and the critic reports no issues, the actual HWPX will render correctly in Hancom Office (especially after removing linesegarray, which forces fresh layout calculation).

For detailed verification guidance, see [references/pdf-verification.md](references/pdf-verification.md).

---

## Dependencies

```bash
npm install @ssabrojs/hwpxjs
```

- **hwpxjs**: `npm install @ssabrojs/hwpxjs` - reading, writing, HTML conversion, HWP→HWPX conversion
- **pyhwp2md**: Converting HWP/HWPX to Markdown (alternative)
- **LibreOffice**: PDF conversion (auto-configured via `scripts/office/soffice.py`)
- **Poppler**: `pdftoppm` for PDF to images
- **reportlab**: PDF verification rendering (`pip install reportlab` - auto-installed by verify_hwpx.py)
