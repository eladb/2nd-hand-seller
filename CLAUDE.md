# Apartment Renovation Sale – Listing Process

## Overview

We are selling items from an apartment renovation. For each item, we research the market and prepare listings for **Yad2** (yad2.co.il) and **Facebook Marketplace** (facebook.com/marketplace).

Each product has its own subdirectory under `marketplace/` with photos and a **`LISTING.md`** file containing all listing data.

## LISTING.md Structure

Each product directory contains a `LISTING.md` file with the following sections:

| Section | Description |
|---------|-------------|
| פרטי מוצר | Product details table: דגם (model), לינק רשמי (official URL), קטגוריה (category), פוסט פייסבוק (Facebook URL), פוסט יד2 (Yad2 URL) |
| מוצרים דומים | Links to similar listings on Facebook Marketplace / Yad2 (for comparison) |
| מחירי שוק | Price table: מינימום, מקסימום, ממוצע, מחיר מבוקש |
| כותרת לפוסט | Listing title in Hebrew |
| תיאור לפוסט | Listing description in Hebrew |

## Product Photos

Each product has a subfolder under `marketplace/` with photos taken by us.
- Check the subfolder first — the photos may already contain model/spec labels that help identify the product.
- Photos are all image files (*.jpeg, *.jpg, *.png, *.webp) in the product's subfolder — they are NOT listed in LISTING.md.

---

## Skills

This project uses custom Claude Code skills (defined in `.claude/skills/`):

| Skill | Description |
|-------|-------------|
| `/research-product <name>` | Identify product from photos, find official URL, research market prices on Yad2 & Facebook Marketplace, write Hebrew listing, update LISTING.md |
| `/process-photos <name>` | Process and enhance product photos using the Gemini API (`scripts/gemini-edit-image.py`). Fixes orientation/colors/lighting, produces 3-4 authentic-looking photos. Requires `GEMINI_API_KEY` env var and `google-genai` + `Pillow` Python packages |
| `/post-to-facebook <name>` | Post a listing to Facebook Marketplace using browser automation (BrowserMCP). Reads data from LISTING.md, fills in the form, publishes |
| `/post-to-yad2 <name>` | Post a listing to Yad2 using browser automation (BrowserMCP). Reads data from LISTING.md, fills in the form, publishes |

## Required MCP Servers

The following MCP servers must be configured in Claude Code for the skills to work:

| MCP Server | Tools Prefix | Purpose |
|------------|-------------|---------|
| **browsermcp** | `mcp__browsermcp__browser_*` | Browser automation for posting listings to Facebook Marketplace and Yad2. Used by `/post-to-facebook` and `/post-to-yad2` skills. Tools: `navigate`, `click`, `type`, `snapshot`, `screenshot`, `press_key`, `select_option`, `hover`, `wait`, `go_back`, `go_forward`, `get_console_logs` |
| **excel** | `mcp__excel__excel_*` | Reading/writing Excel spreadsheets. Tools: `read_sheet`, `write_to_sheet`, `describe_sheets`, `create_table`, `format_range`, `copy_sheet` |

### Additional Dependencies

- **`scripts/gemini-edit-image.py`** — Helper script for photo processing via Gemini API. Requires:
  - `GEMINI_API_KEY` (or `GOOGLE_API_KEY`) environment variable
  - Python packages: `google-genai`, `Pillow`

---

## Listing a Product

To research and list a product, use the skill:

```
/research-product <product-name>
```

This runs the full process: identify product from photos, find official URL, research market prices on Yad2 and Facebook Marketplace, write the Hebrew listing, and update the product's `LISTING.md`.

To post a product to Facebook Marketplace:

```
/post-to-facebook <product-name>
```

To post a product to Yad2:

```
/post-to-yad2 <product-name>
```

---

## Completed Products

| מוצר | דגם | מחיר מבוקש | סטטוס |
|------|-----|-----------|-------|
| מקרר | Bosch KGN57X40IL | 1,200 | completed |
| ארון | IKEA PAX + VIKEDAL | 1,000 | completed |
| מדיח | SMS4HMI05E | 700 | completed |
| תנור | HB33AB650 | 800 | completed |
| כיריים | SHG6050W | 450 | completed |
| מיטת קומותיים | קומותיים במבי עם מיטת חבר | 1,000 | completed |
| תמי 4 | Bubble Bar Plus | 850 | completed |
| ספה | Peggy Mid-Century Chaise Sectional | 1,500 | completed |

---

## Tips & Notes

- **Yad2 vs Facebook**: Facebook Marketplace tends to have higher prices; Yad2 is more competitive. Use both for price range.
- **Exact model match**: Always try to find the exact same model number listed somewhere — it's the strongest price signal.
- **Photos**: Good photos sell faster. Make sure existing photos in the subfolder show front view + spec label. Add more if needed.
- **"מוצרים דומים" section**: Prefer Facebook Marketplace links, but Yad2 links are also useful for context.
- **Avoid overpricing**: Items have been sitting — price to sell, not to keep.
- **Update `index.html`**: After running any skill, update the `index.html` file at the project root with all the latest information from all listings (both the dashboard/summary view and individual product details).
