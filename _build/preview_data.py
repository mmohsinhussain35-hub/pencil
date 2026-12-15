# -*- coding: utf-8 -*-
"""Approved posts (Organic Posts Approved/) and reels (Reels/) only, with captions copied from PENCL DEC (1).xlsx.
creative: PNG path relative to the folder root, or ("reel", [(label, mp4 in Reels/), ...], poster key, duration)."""

HT = "#RealEstateDevelopment #LandDevelopment #Underwriting"
A = "Organic Posts Approved/"

POSTS = [
 dict(date="2026-12-16", theme="Check Your Math (Pro Forma Audit)", type="Static", funnel="MOFU",
      creative=A + "01_Check-Your-Math_Pro-Forma-Audit.png",
      caption=f"""Every pro forma looks clean until someone else runs the numbers.

Pencl can save you from a costly mistake before it's too late.

Drop your spreadsheet (xlsx or csv) into Pencl's Check Your Math. It reads your numbers, flags where they differ from Pencl's, and gives you a straight verdict: GO or NO-GO.

Check your pro forma at penclit.com.

{HT}"""),
 dict(date="2026-12-19", theme="Myth vs. Fact: cheap land is a bargain", type="Reel", funnel="MOFU",
      creative=("reel", [("", "Myth vs Fact Final.mp4")], "myth", "0:29"),
      caption=f"""Cheap land isn't always a bargain. Usually, it's cheap for a reason.

It floods. Nobody's sure who owns it. You can't drive to it. There's no water or power. The city says no. Or nobody else wanted it.

Find the catch before you buy. Pencl shows you the flood zone, the zoning and what the land can actually support, in minutes.

What's the cheapest "deal" you ever walked away from? 👇

penclit.com

{HT}"""),
 dict(date="2026-12-20", theme="Brand: How do you pronounce Pencl?", type="Reel", funnel="TOFU",
      creative=("reel", [("", "Pencl Pronunciation 1.mp4")], "pronunciation", "0:19"),
      caption=f"""Pen-kul? Pen-clay? Pinkle? 🤔

It's Pencl. Just like pencil.

We dropped a letter, not the attention to detail. How did you say it the first time? Be honest 👇

penclit.com

{HT}"""),
 dict(date="2026-12-21", theme="Engagement: your rule of thumb", type="Static", funnel="TOFU",
      creative=A + "05_Engagement_Your-Rule-Of-Thumb.png",
      caption=f"""Every developer has one rule of thumb they swear by.

Ours is simple: Put the pencil to it.

Some use one for lot counts. Some for land price. Some for how long a deal will really take.

What's yours? Drop it in the comments 👇

{HT}"""),
 dict(date="2026-12-22", theme="Benefits Explained: Know your maximum land offer", type="Static", funnel="BOFU",
      creative=A + "R3_Know-Your-Maximum-Land-Offer.png",
      caption=f"""Knowing the most you should pay for land isn't about lowballing the seller. It's about not approaching the project wrong from day one.

Every dollar you overpay for land comes directly out of your projected profit.

Pencl works out your maximum land offer from your numbers. Try it free for 14 days at penclit.com.

{HT}"""),
 dict(date="2026-12-24", theme="Expectation vs. Reality: make millions", type="Reel", funnel="TOFU",
      creative=("reel", [("V1", "Expectation vs Reality V1.mp4"), ("V2", "Expectation vs Reality V2.mp4")], "expectation", "0:20"),
      note="Two versions, V1 and V2. Only the music is different; the video and caption are the same.",
      caption=f"""Expectation: buy land, build houses, make millions.
Reality: financing, contingency, developer fees... make thousands. 😅

The costs you don't plan for are the ones that shrink your margin. Check the deal in Pencl before you're in too deep.

Developers, how close is this? 👇

{HT}"""),
 dict(date="2026-12-29", theme="Year-end: don't carry dead deals into 2027", type="Static", funnel="MOFU",
      creative=A + "06_Year-End_Dont-Carry-Dead-Deals.png",
      caption=f"""Every developer ends the year with a folder full of "maybe" deals.

Before January, run each one through Pencl: how much of the land you can actually build on, how many lots fit, and the most you should pay for it.

Keep the GOs. Drop the NO-GOs. Start 2027 with a clean desk.

Put the pencil to it. penclit.com

{HT}"""),
 dict(date="2026-12-30", theme="Before vs. After: 15 tabs vs. 1 feasibility sheet", type="Reel", funnel="BOFU",
      creative=("reel", [("", "Before vs After (Final).mp4")], "before-after", "0:16"),
      caption=f"""Before Pencl: 15 Excel tabs open.
After Pencl: 1 feasibility sheet.

Verdict, returns and costs, all in one place, built on the same spreadsheet our founder used on his own deals.

Start 2027 with your whole deal on 1 sheet. Try it free for 14 days at penclit.com.

{HT}"""),
 dict(date="2027-01-01", theme="New Year: Here's to fewer NO-GOs", type="Static", funnel="TOFU",
      creative=A + "03_Happy-New-Year_Fewer-NO-GOs.png",
      caption=f"""Happy New Year from Team Pencl.

Wishing our peers across the industry a 2027 filled with clean numbers, smooth approvals, and deals that hold up from first look to closing.

Put the pencil to your next deal.

{HT}"""),
 dict(date="2027-01-02", theme="Testimonials: What Pencl users are saying", type="Reel", funnel="BOFU",
      creative=("reel", [("", "Pencl Testimonials.mp4")], "testimonial", "0:31"),
      caption=f"""Don't take our word for it.

Developers, realtors and lenders are using Pencl to check lot counts, answer client questions faster and get a clear read on a deal.

See what they see. Try Pencl free for 14 days at penclit.com.

{HT}"""),
 dict(date="2027-01-04", theme="Build-to-Sell vs. Lot Sale (2027 Strategy)", type="Static", funnel="MOFU",
      creative=A + "07_Lot-Sale-vs-Build-To-Sell.png",
      caption="""Planning your next development for 2027? The same piece of land can generate different returns depending on whether you sell finished lots or build and sell homes. Factoring in construction costs, timelines and interest can help you determine which approach makes more financial sense.

On Pencl, you can assess both:

(1) Land Development: finished lots, sold to a builder
(2) Build-to-Sell: homes you build and sell

Run each one, then compare your profit, margin and return on your cash before you sign anything. Link in the first comment."""),
 dict(date="2027-01-06", theme="Before You Buy: Check these 4 things", type="Static", funnel="MOFU",
      creative=A + "R1_Before-Buying-Land_Check-These-4-Things.png",
      caption=f"""Before you make an offer on land, check these four things:

1. Zoning: what are you allowed to build here?
2. Flood zones: how much of it can you actually build on?
3. Lot count: how many lots fit once roads and drainage take their share?
4. Road access: can you get in, and can utilities reach the site?

Skip one, and it'll find you later, usually after you've already spent money.

Pencl shows the zoning and flood zone for any parcel and estimates your lot count in minutes. https://penclit.com/import/#start

🔖 Save this for your next site visit.

{HT}"""),
 dict(date="2027-01-07", theme="Spreadsheet Audit: Every deal pencils at 9 PM", type="Static", funnel="MOFU",
      creative=A + "04_Every-Deal-Pencils-At-9PM.png",
      # sheet says "making almost any deal like a winner"; "look" added for the preview
      caption=f"""Late-night underwriting has a way of making almost any deal look like a winner. A deal that looks profitable at 9 PM might tell a different story the next morning.

Overlooked expenses, missing interest costs and overly optimistic sales projections can make a deal look more profitable than it actually is.
Validate your numbers before committing capital.

Run your next deal through Pencl: https://penclit.com

{HT}"""),
]
