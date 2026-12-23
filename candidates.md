# Fridge Dating Profile — Rounds

## Round 1 — Candidates (all within 200-char limit)

| # | Candidate | Chars |
|---|-----------|------:|
| 1 | Seeking a finisher. About me: three mustards, wilted greens, and a mystery container I've agreed not to name. Green flags: I play it cool, but I only light up when you open me. | 176 |
| 2 | Seeking someone who finishes what they start. I hold three mustards, a wilting greens bouquet, and a container I've agreed not to name. I only light up when you open me. | 169 |
| 3 | About me: three mustards, a bag of greens in hospice, and a mystery container I've agreed not to discuss. Seeking someone decisive. I only shine when you open me. | 162 |
| 4 | Single fridge, three mustards, one salad on life support, and a back-row container we don't discuss. Seeking a finisher. Green flag: I only shine when you open me. | 163 |
| 5 | About me: three mustards, wilted greens I call 'fresh-ish,' and a container at the back I call 'Later.' Seeking a finisher. Green flags: I keep the light on for you. | 165 |
| 6 | I'm a fridge with three mustards, a bag of greens that's mostly apology, and a container I've refused to discuss. Seeking someone who opens me and finishes what's inside. | 170 |
| 7 | About me: three mustards, one wilted greens bouquet, and a mystery container named 'Later.' Seeking a finisher. Green flags: I have a light and I'm not afraid to use it. | 169 |
| 8 | Seeking a finisher. About me: three jars of mustard, a bag of greens quietly composting, and a back-row container I refuse to name. Green flags: I only judge when the door opens. | 178 |
| 9 | Three mustards, wilted greens, and a container I've agreed not to name. About me: I keep things cold, but I only light up when you open me. Seeking a finisher. | 159 |
| 10 | Seeking a finisher. About me: three mustards, wilted greens turning into a smoothie I didn't authorize, and a container I've agreed not to name. I only light up when you open me. | 178 |

All 10 candidates are <= 200 characters (max 178).

## Round 2 — Top 4 ranked against the criteria

Criteria: punchline first; specific + surprising observations; convincing
appliance voice; reads like a dating profile. Cliches are disqualifying.

1. **#3 (162)** — "bag of greens in hospice" is the freshest punchline in
   the batch and "mystery container I've agreed not to discuss" is specific
   and ominous. "Seeking someone decisive" + "I only shine when you open
   me" gives a clean appliance voice. Shortest of the serious contenders.
2. **#4 (163)** — "Single fridge" is the best dating-profile frame in the
   batch, and "salad on life support" lands. Loses to #3 only because the
   dying-produce joke is the same family as #3 and the list is one beat
   long before the hook.
3. **#1 (176)** — Best clincher ("play it cool ... only light up when you
   open me"), but it opens on plain "wilted greens" — the prompt's own
   stock image — and spends 176 chars getting there.
4. **#10 (178)** — "smoothie I didn't authorize" is genuinely surprising,
   but it is the longest line here and reuses "light up" from #1, so the
   surprise does not compound.

Brutal cuts:
- #9: "I keep things cold" is the exact generic-cold cliche the brief bans.
- #5: "keep the light on for you" is sentimental, not a fridge observation.
- #7: "not afraid to use it" is a borrowed gun joke; the appliance voice slips.
- #2 and #6: end on obligation ("finishes what's inside") not a punchline.
- #8: "I only judge when the door opens" is good, but "quietly composting"
  is softer than "in hospice" and the line runs 178 chars.
- Repeated "hospice/life support" suggests thinning the death joke to one
  clean hit. "Wilted greens" as bare phrasing stays out; the twist must be new.

## Round 3 — Polished winner

Final text:

> About me: three mustards, a bag of greens in hospice, and a mystery container I've agreed not to discuss. Seeking a finisher. Green flags: I only shine when you open me.

Exact character count: **169** (<= 200).

Changes from #3 (162): added "Seeking a finisher." and "Green flags:" to hit
the dating-profile beats the brief asks for; swapped "someone decisive" for
"a finisher" so the dating ask ties directly to the fridge's own complaint.
No links, names, personal details, ads or file references.

## Final constraint-by-constraint verification (on `/output/entry.txt`)

| Check | Result |
|-------|--------|
| <= 200 chars (actual 169) | PASS |
| one line, no newline | PASS |
| dating-profile beats (about me / seeking / green flags) | PASS |
| fridge specifics (three mustards, greens in hospice, mystery container) | PASS |
| appliance voice ("I only shine when you open me") | PASS |
| no generic cold / leftovers / expiry | PASS |
| no links | PASS |
| no account names / personal details | PASS |
| no ads | PASS |
| no file references | PASS |
| exact count matches Round 3 (169) | PASS |

All 11 checks passed. `main.py` printed the line and wrote `/output/entry.txt`
(stdlib only; falls back to local `output/` on OSError).
