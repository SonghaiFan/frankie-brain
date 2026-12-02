# Behind Frankie Brain web

Research date: 2026-12-02. App source inspected at commit
`91f91bc35c8aab153603cd831db14ff0caab543d`; the landing changes do not alter
that application code. This note separates verified implementation from
interpretation and unknown origin stories.

## Is there a useful introduction beyond the app?

Yes. The useful material is how a task is constructed, what its score means,
and how a browser can preserve a process without recording a video. This is
an editorial reading of inspectable code, not a second copy of the app.
The page should open with exactly one real app capture and its app link;
the remainder should be spacious reading, static explanatory notation and
direct source links. No playable grid, answer input, screenshot carousel or
replay controls belong in that narrative.

## Confirmed claims and owning sources

| Claim | Status | Direct evidence |
| --- | --- | --- |
| The built-in default is a 5×5 digit grid in direct order; Gorbov is a separate 6×6 preset. | Confirmed implementation | [`schulteCore.ts`, lines 15–43](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/games/schulte/schulteCore.ts#L15-L43) |
| Position shuffling and target order are separate operations. The shuffle is the descending-index swap commonly called Fisher–Yates; direct, reverse and shuffled target sequences are constructed independently. | Confirmed code; algorithm name is descriptive identification | [`schulteCore.ts`, lines 275–288](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/games/schulte/schulteCore.ts#L275-L288), [`SchulteGame.tsx`, lines 507–522](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/games/SchulteGame.tsx#L507-L522) |
| This implementation's Gorbov order pairs black and red symbols of the same value. It must not be presented as every historical version of a red/black table. | Confirmed implementation, deliberately narrow | [`schulteCore.ts`, lines 302–343](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/games/schulte/schulteCore.ts#L302-L343) |
| Division questions are built by choosing an integer quotient and divisor, multiplying to obtain the dividend, then selecting which slot is hidden. | Confirmed implementation | [`MathGame.tsx`, lines 38–76](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/games/MathGame.tsx#L38-L76) |
| A Schulte score is elapsed milliseconds, whereas a Math score counts correct answers. They are different measures. | Confirmed model | [`types.ts`, lines 77–88](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/types.ts#L77-L88), [`SchulteGame.tsx`, lines 609–626](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/games/SchulteGame.tsx#L609-L626), [`MathGame.tsx`, lines 216–231](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/games/MathGame.tsx#L216-L231) |
| The 2010 Owen et al. trial reported improvement on trained tasks without evidence of transfer to untrained tests. It was not a study of Frankie Brain. | Confirmed study result, limited to that study | [Author manuscript, abstract and results, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2884087/), DOI [10.1038/nature09042](https://doi.org/10.1038/nature09042) |
| Schulte records click number, elapsed time, cell index and error flag. Pointer positions are normalized to the container; points are added only when a pointer event is more than 20ms after the previous recorded point. This is event sampling, not a guaranteed 50Hz recorder. | Confirmed implementation | [`SchulteGame.tsx`, lines 540–550 and 588–616](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/games/SchulteGame.tsx#L540-L616), [`types.ts`, lines 11–26](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/types.ts#L11-L26) |
| Replay advances from animation-frame deltas, scales by playback speed and linearly interpolates stored pointer samples. It is reconstruction from events, not a video recording. | Confirmed implementation | [`SchulteReplay.tsx`, lines 36–100](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/SchulteReplay.tsx#L36-L100) |
| Current active-number reconstruction uses the maximum successful clicked number plus one. Therefore, avoid claiming pixel-perfect or rule-complete replay for every reverse/random/Gorbov or shuffle-on-click variant. | Confirmed limitation; implications are reasoned from the model | [`SchulteReplay.tsx`, lines 102–113](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/SchulteReplay.tsx#L102-L113), [`SchulteGame.tsx`, lines 653–659](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/games/SchulteGame.tsx#L653-L659) |
| Schulte elapsed timing uses `Date.now()` differences, while Math response intervals use `performance.now()` differences. The entire implementation must not be described as monotonic-clock timing. | Confirmed implementation | [`SchulteGame.tsx`, lines 540–588](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/games/SchulteGame.tsx#L540-L588), [`MathGame.tsx`, lines 394–411](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/games/MathGame.tsx#L394-L411) |
| The web platform distinguishes wall-clock time from monotonic measurement time. The latter does not decrease due to clock adjustments. | Confirmed standard context; not an app precision guarantee | [W3C High Resolution Time, clocks and `now()`](https://www.w3.org/TR/hr-time-3/#sec-clocks) |
| Main practice history is parsed, validated and capped at 300 entries, then serialized to `localStorage`. Native iOS data is separate. | Confirmed implementation and project documentation | [`BrainTrainer.tsx`, lines 12–13 and 152–178](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/src/components/BrainTrainer.tsx#L152-L178), [`README.md`, line 26](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/README.md#L26) |
| Web Storage provides separate storage areas for sites. Browser-local history is not an automatic cloud backup or cross-origin sync mechanism. | Confirmed standard context plus this app's implementation | [WHATWG HTML, Web Storage introduction](https://html.spec.whatwg.org/multipage/webstorage.html#introduction-15), [project README](https://github.com/SonghaiFan/frankie-brain/blob/91f91bc35c8aab153603cd831db14ff0caab543d/README.md#L24-L26) |

## Interpretation that can be used, clearly as interpretation

- Separating **where a symbol appears** from **which symbol comes next** makes
  the task definition visible in code. Changing either changes what is being
  compared. This is an architectural reading, not a documented founder motive.
- Constructing an arithmetic question from a known relationship avoids first
  drawing an arbitrary expression and later rejecting unsuitable division.
  This is a reasoned explanation of the code path, not measured generator speed.
- An event model is compact and inspectable, but it preserves selected facts,
  not everything a screen recording would preserve. This follows from stored
  fields and replay logic; no storage-size or performance number is claimed.

## Unknown or intentionally excluded

- No reliable user-authored account of why the author first made Brain was
  found in README, guide or audited documentation. Do not invent an anecdote.
- No first-party historical source for Schulte's original invention was
  established in this pass. Explain **this app's task**, not an origin myth.
- No evidence establishes cognitive transfer, IQ improvement, treatment or
  health outcomes for this app. The external study supplies context, not an
  evaluation of this implementation.
- No benchmark establishes timing precision, constant pointer sample rate,
  guaranteed storage retention or universal replay fidelity.

## Proposed reading structure

1. **Rules create the task.** Position versus sequence; constructive arithmetic.
2. **A score answers a specific question.** Different measures and a careful
   distinction between practice and transfer, with the primary study linked.
3. **A process becomes data.** Events, pointer interpolation and the two clock
   choices in the actual web source. Static notation, no app controls.
4. **A record belongs somewhere.** Browser-origin history and its boundaries.

Exactly one authentic app image at the opening. The collected screenshots and
GIF remain in the inventory as provenance, but are not repeated in the reading
narrative. The native iOS page covers native architecture separately.

## Research method

Primary app code and official standards own technical claims. The accessible
author manuscript owns the study summary; Nature's direct page redirected to
an inaccessible identity endpoint. No secondary commentary was used. No paid
calls, user history or environment credentials were accessed. The research
skill's default background delegation was superseded by the user's explicit
one-agent-per-App requirement.
