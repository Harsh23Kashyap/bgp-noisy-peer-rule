# UI spec: study-019

## Audience and job

A network measurement researcher (first reader: the paper's last author) who wants to know in under a minute what was checked, on which collector and days, and whether the answer holds. Second reader: someone who opens one router and checks its numbers by hand. The job: read the finding with its denominator, see the control beside it, open one router's evidence, compare it with another router, and export a verdict file that a bundled checker accepts.

## Direction

- Product: an independent check of how the BGP zombies paper picks the peer routers it leaves out, on RIPE RIS collector rrc25.
- Character: exact, nocturnal, plain.
- World: a router console and a looking-glass terminal on a night shift. Dark ink tinted toward green, phosphor green used only where a route is still stuck after withdrawal.
- Bright element: the router strip, one dot per router for its 90-minute stuck rate, against the 4.5% rule line.

## Type pairing

Seravek for headings and text (system face on macOS, falls back to Gill Sans, then system sans). ui-monospace (SF Mono, Menlo) for peer addresses, prefixes and counts, with tabular figures. Sizes: 15px small, 17px body, 21px h3, 28px h2, 40px h1 (clamped down on phones). Weights 400 and 600 only.

## Palette with contrast

Declared in palette.json and checked by QA. Dark is the default; light follows the system setting.

- Dark: page #0f1413, raised #171e1c, text #dfe6e0 (14.63:1 on page), muted #9aa79f (7.44:1), control and chart lines #5b6a63 (3.26:1), accent #6cc417 (8.45:1 on page, used for stuck-route marks, the rule line and the focus ring).
- Light: page #f3f5ef, raised #ffffff, text #17201b (15.19:1), muted #4f5c55 (6.38:1), accent ink #2f6a00 for text and marks on light (6.01:1), control and chart lines #7d8a83 (3.28:1).

## Spacing

4px base. Steps 4, 8, 12, 16, 24, 32, 48, 72. Sections separated by 48; items inside a group by 8 or 12. Max text measure 68ch. The paper and extension detail sits behind a native disclosure so the result and router bench come first, with the full explanation available on demand.

## Layout archetype

Router console. The first screen puts the question, finding, denominator, control result, saved-router ledger and bench action in view. The paper and extension detail is available through a native disclosure. The bench has a router list, evidence sheet, compare picker, a four-step rule walk-through and export. One measured chart follows, then closed disclosures for methods and limits, evidence, sources and licenses. Columns stack below 60rem and at 200% text.

## Signature visualisation

The router strip: a horizontal 0 to 12% axis, the 4.5% rule as a vertical phosphor line, one dot per router (our 90-minute rate on rrc25, 7 to 9 June 2024) and, on each flagged router's row, a hollow tick at that router's Table 5 value at 1.5 hours (Table 5 names each router; checked in the PDF during the audit). Drawn as inline SVG with text labels outside the plot, so it survives 250% text.

## Control states

Buttons: hairline border, raised surface; hover one surface step lighter; pressed aria-pressed=true with a 2px accent left rule and accent text; focus a 3px accent outline at 2px offset; disabled 50% opacity, never used for primary actions. Loading: status line with aria-busy. Error: one sentence explaining the saved results did not load, and a Retry button.

## Motion

One user-started walk-through of the rule in 4 steps at 1.2 s per step, pausable, stops at the last step, pauses when the tab is hidden. Under reduced motion the Play button is hidden and all 4 steps show at once. No load animation, no hover scale.

## Copy tone

Plain statements with denominators. Every heading names its setting: collector, days, threshold. No exclamation marks, no hype words, no greeting. Labels in sentence case without trailing periods.

## References used

1. RIPE RIS raw data browser listing (data.ris.ripe.net): file names and collector ids set in mono, which decided the mono role for addresses and counts.
2. bgp.tools and the RIPEstat looking glass: dense key and value rows for one prefix or peer, which informed the evidence sheet as a pair list instead of cards.
3. The paper's Fig. 2 (rate against threshold with and without the noisy peers): decided that the one chart compares routers against a threshold line rather than plotting time.
4. Unslop signs list (Damir Sokolovsky, CC BY 4.0): no glows on the green, one accent used for one meaning, hairlines not borders.
5. A green-on-black terminal: decided the tinted dark ramp, kept low in chroma so the phosphor accent is the only bright thing.
