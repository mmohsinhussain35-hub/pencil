# Pencl: organic social statics (LinkedIn · Facebook · Instagram)

These are for Pencl's **brand pages**, not the founder. They come from `Pencl.xlsx` (8 static posts).
There is **one design per post**, at 1080 × 1350 (4:5). The same PNG works in the feed on all three platforms.

| # | File | Post theme | Funnel | Visual idea |
|---|---|---|---|---|
| 1 | `01_Check-Your-Math_Pro-Forma-Audit.png` | Check Your Math (pro forma audit) | MOFU | A tilted pro forma sheet, pencil-checked line by line. The interest carry is circled as "missing?", with a "?" on net profit. "Check Your Math →" button. |
| 2 | `02_Merry-Christmas_A-Deal-That-Pencils.png` | Holiday | TOFU | A Christmas tree drawn as a subdivision plat: lots on both sides of a centre street, ornaments, an orange star, and a detention pond for the trunk. |
| 3 | `03_Happy-New-Year_Fewer-NO-GOs.png` | New Year | TOFU | Dark green with copper fireworks, a big "2027", and "NO-GOs." as a red stamp. |
| 4 | `04_Every-Deal-Pencils-At-9PM.png` | Spreadsheet audit | MOFU | Night/morning split. At 9 PM the same sheet says GO. At 7 AM the lot price, interest and sales pace are flagged, and it asks "Still a GO?". |
| 5 | `05_Engagement_Your-Rule-Of-Thumb.png` | Engagement | TOFU | A wooden "rule of thumb" ruler with a Pencl pencil, "What's yours? 👇", and a mock comment box. |
| 6 | `06_Year-End_Dont-Carry-Dead-Deals.png` | Year-end clean-out | MOFU | Parcel cards scored out of 100. GOs are kept; the NO-GOs fade and fall away. Uses the "Put a Pencl to it" CTA pill. |
| 7 | `07_Lot-Sale-vs-Build-To-Sell.png` | 2027 strategy | MOFU | A vs B cards: empty staked lots against lots with homes. Below: profit, margin and cash return, each still "?". |
| 8 | `08_Tip-Tuesday_Drive-By-When-It-Rains.png` | Pencl Tip Tuesdays | TOFU | A rainy, moody land photo with a "Pencl Tip Tuesdays" series badge. |

## Before posting

- **Post 2 caption typo:** "seems **to** good to be true" should be "seems **too** good to be true".
- **Post 4 caption:** Instagram doesn't make caption links clickable. On Instagram, say "link in bio" instead of the URL.
- **Post 7 caption** says "Link in the first comment". That works on LinkedIn and Facebook. On Instagram, use "link in bio".
- **Illustrative numbers:** the parcel names, scores and dollar figures in Posts 1, 4 and 6 are made up for illustration. They are not customer data.
- **Post 1 caption:** it says the file "is read on your device and never sent to Pencl". Confirm that's how Check Your Math works today.

## Rebuild

From `_build`, run:

```powershell
python social.py
```

To rebuild only some posts:

```powershell
python social.py P1 P4
```

It needs Microsoft Edge or Chrome; `tools.py` finds whichever is installed. All design code is in `_build/social.py`. Fonts and the land photo are in `_assets/`.

## Client preview: Pencl_Social_Preview.html
Double-click `Pencl_Social_Preview.html` to open it in Chrome or Edge. It shows every finished post and reel from the caption sheet (16 Dec 2026 to 8 Jan 2027) as it will appear on Facebook, Instagram and LinkedIn, with the real captions.
- The buttons at the top filter by platform (All 3 / Facebook / Instagram / LinkedIn) and by type (Posts / Reels).
- **Present** shows one post per screen. Use the arrow keys to move and Esc to exit.
- The page loads images and videos from this folder. To send it, zip the whole `Pencl_Organic_Social_Posts` folder.
- To rebuild after editing captions in `_build/preview_data.py`, run `python _build/preview.py`.
