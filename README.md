# _dash Snapshot

**A free Claude skill that shows your business back to you.**

Drop in your scattered business files (deck, plan, sales sheet, notes) and
Claude builds one interactive page that shows:
- where the business stands, as your own evidence shows it;
- the 1–3 decisions in front of you, and what must be true for each;
- the questions your files can't answer yet.

Every claim is labelled as known, estimated, assumed or unknown, and it
won't invent numbers. On request, it turns the page into a short
presentation for a specific audience (investors, a bank, partners, your
team), with a PDF.

**See a finished example first (no install needed):**
https://alexhaede.github.io/dash-snapshot-skill/demo/lindqvar-v0.8.html
(Lindqvar is a made-up company, and the two photos are from Unsplash.)

This is a **proof of concept**, and I'm looking for a few founders and
owner-led businesses to try it and tell me honestly what works and what
doesn't.

## What you need
- A Claude account (claude.ai) on a plan that includes Skills: Pro, Max,
  Ultra, Team or Enterprise. Anthropic's help pages differ on whether the
  Free plan can upload skills.
- **Code execution** switched on: Settings → Capabilities → "Code execution
  and file creation".

## Install (2 minutes)
1. Download **`dash-snapshot.zip`** from the
   [latest release](../../releases/latest).
2. In claude.ai: **Customize → Skills → "+" → Create skill → Upload a
   skill**, and choose the zip. (On some versions it's under Settings →
   Capabilities → Skills.)
3. It worked when **dash-snapshot** appears in your skills list, switched
   on.

## First run (15–20 minutes)
1. Start a new chat and attach your files. A few rich files work best: a
   plan or deck, sales by product or customer, a list of your top
   customers.
   *No suitable files? Use the fictional demo company in [`demo/`](demo/).*
2. Type: **"Run a _dash Snapshot on these files."**
3. Claude first proposes a short storyline. Correct anything that's wrong;
   it's your business.
4. You get your page. Tap any underlined figure to see where it comes
   from.
5. Optional: **"Present or save" → "Make a presentation…"**, then paste
   into the chat.
6. Keep the **world file** it gives you at the end. Next time, drop it in
   with new files and the picture updates instead of starting over.

## Privacy
Everything runs in **your own** Claude account. Your files and your page
are never sent to me. At the end, Claude writes a short "method note" with
no business data in it; you can choose to share it.

## Feedback
5 short questions, about 3 minutes: **[Feedback form](https://tally.so/r/xVY9Pr)**

## What's in this repo
- `dash-snapshot/`: the skill itself (the same content as the zip).
- `demo/`: three files for **Lindqvar Seal Systems GmbH, a fictional
  company** (any resemblance to a real company is unintended).
