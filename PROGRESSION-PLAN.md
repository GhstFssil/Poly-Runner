# Level progression: plan
Status: written 2026-12-11, not started. Ricky decides when it starts. Comes from the BACKLOG item R261206: levels locked to one character, with the best rank, high score and bonus goal tracked for each level, and Dev Mode able to skip the locks. Questions for Ricky are marked **Q1** to **Q8**, each with a recommended answer (Rec) and how confident it is. Terms marked **(proposed)** go into GLOSSARY.md in the change that builds them.

## Where it stands (v218)
- **Score and rank already exist.** The Level Cleared screen (`runScore`, `src/ui/screens.js`) works out the score: 100 for every tenth of a second left on the clock, doubled for each heart she has left, plus 1 for every Seg. The rank is a letter, S to E, taken from that score. A layout can set its own `ranks`, otherwise `RATINGS` applies.
- **Nothing is saved after a run.**
- **Every level asks for a character first** (`pickThen`). The choice is kept in `pr_char`.
- **Dev Mode is open to anyone** from the title page and the pause menu.

## Phases (area named first, one area at a time)
**Phase 1: data (ui, data). About 1 session.**
- A layout gets a `char` key (its one character) and a `bonus` key (its bonus goal) **(proposed)**.
- A new localStorage key, `pr_progress` **(proposed; frozen once it ships)**, holds for each level: unlocked, best score, best rank, best time and bonus done.

**Phase 2: locks (ui). About 1 session.**
- Level Select shows each level as open or locked, its best rank and high score, and a bonus star.
- A level with a `char` skips the character picker.

**Phase 3: recording (ui). About 1 session.**
The Level Cleared screen saves a new best, shows "New best!", and unlocks the next level (**Q2**). Runs that don't count are left out (**Q6**).

**Phase 4: bonus goals (sandbox, Path Editor). About 1-2 sessions.**
- Each level picks its goal in the Path Editor (layout settings), from the kinds in **Q5**.
- The goal is checked during the run, and the Level Cleared screen shows whether it was met.

**Phase 5: Dev Mode (ui). Under 1 session.**
Three switches **(proposed)**:
- Unlock All Levels
- Play As Any Character (the picker comes back)
- Reset Progress

## Scope and order
Total: about 3-5 sessions. Phases 1 to 3 can ship on their own, before bonus goals.

## Questions for Ricky
- **Q1. "Locked to one character."** Does each level have one fixed character, set in its layout? **Rec:** yes. Grass Canyon is Molly, and you set Oceana Crags and Sunset Hill (75%).
- **Q2. What unlocks a level.** **Rec:** clearing the level before it, at any rank. Grass Canyon starts open (70%).
- **Q3. What sets a rank.** **Rec:** keep today's rank from the score. The best rank is the rank of the best score (80%).
- **Q4. What a score counts.** **Rec:** keep today's formula (clock, hearts, Segs). A bonus goal gives a star, not points (65%).
- **Q5. What a bonus goal is.** **Rec:** one per level, chosen from a short list: all Segs, no damage taken, under a set time, every target broken (60%).
- **Q6. Which runs count.** **Rec:** a run doesn't save bests if any of these is on: Invulnerable, a changed built-in dial, Unlock All Levels, or a character other than the level's own (80%).
- **Q7. Where progress is kept.** **Rec:** in this browser only for now. Syncing through the Tavern Account is a later item (75%).
- **Q8. Hiding Dev Mode from players.** **Rec:** not part of this plan. Dev Mode stays open as it is today (70%).
