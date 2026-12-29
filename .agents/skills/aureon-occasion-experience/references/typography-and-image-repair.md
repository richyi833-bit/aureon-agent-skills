# Preventing AI-generated spelling and glyph defects

## Confirmed failure from first pilot
An approved premium birthday card repeatedly rendered the recipient’s uncommon Chinese name character with an extra stroke or dot. Regenerating the entire artwork did not reliably fix the glyph and risked changing accepted visual details. The problem was raster text generation plus inadequate exact-text quality gates, not a user spelling error.

## Reliable design rule
1. Maintain exact recipient_name, signature, date, tagline, company wordmark and full copy in approved plain text.
2. Generate art with text-free/placeholder areas when possible.
3. Apply typography through a verified font with CJK glyph coverage or approved vector artwork; do not reconstruct the company logo by guessing its geometry.
4. Before signing off compare unusual glyph shape at actual card size and zoomed crop.
5. For a locked master with one bad word, change only a bounded region, preserve nearby artwork and original dimensions.
6. Render one authoritative composite image for both the displayed website and the saved/downloaded image. If an overlay is used in the browser, implement matching exported canvas coordinates or better generate a corrected static PNG.
7. Verify by actually downloading and reopening the saved file. A correct-looking website screenshot alone is insufficient.
8. Record original/master file, patch bounding box, reviewer, browser, output dimension, pass/fail and rollback.

## Anti-patterns
- “Spell correctly” prompt followed by repeated whole-image regeneration.
- Correcting only the web preview while Save still exports an old PNG.
- Distorting 3:4 ratio or offsetting the crop between browser CSS and canvas.
- Publishing an unverified last-minute correction.

These are manual/engineering controls, not a promise that any model will render every language perfectly.
