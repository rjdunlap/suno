# Stitching cues into one piece

Cues longer than their slots, or cues that need to line up with events (a game objective, a scene cut), are joined after generation. Any audio editor or script can do this; the steps are:

1. **Trim** leading and trailing silence from each cue.
2. **Loudness-match** every cue to one integrated loudness target (for example, the level of existing music the score sits beside), with peaks under -1 dBFS.
3. **Place** cue 1 at 0:00. Start each later cue on its planned slot, and cut the outgoing cue on its **bar line** nearest that slot. Bar lines: group the detected beats in fours and take the grouping whose first beats have the strongest onsets.
4. **Crossfade** about 2 s with an equal-power curve.
5. **Anchor the finale** so it ends exactly at the target length; cut the cue before it where the finale starts.
6. **Nudge** a jarring cut by about one bar earlier or later. On the finale, nudging later means dropping that much of its quiet opening so it still ends on time.
7. **Report** each cue's planned and actual start and flag any that drift more than about 10 s from an event they must hit.

Then get a listening review with the stitched file attached (see SKILL.md), and nudge or regenerate the cues it flags.
