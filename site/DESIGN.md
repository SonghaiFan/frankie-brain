# Brain: behind the grid

Dedicated single-App editorial design, revised 2026-12-02 to follow the user's
direction: the introduction adds knowledge behind the App rather than repeating
its interface. Brain web and native iOS are variants of one product, published together in this canonical repository.

## Purpose

The App already explains how to play. The useful companion is a readable account
of how a task is constructed, what a score measures and how browser events become
a record. `RESEARCH.md` audits each substantive claim against exact source lines
or a primary paper/standard, distinguishing confirmed behavior, interpretation
and unknown origin stories. No founder anecdote or cognitive benefit is invented.

## Reading and visual direction

An immersive, enlarged real Schulte capture opens the page with one App action.
It is the **only content image** in the introduction. The rest is generous reading
space, plain-language argument, restrained source-linked notation and a small
amount of optional technical detail.

The original Klein-blue identity survives in the App link, notation and sources.
The paper is a cool neutral, with semantic dark-mode equivalents. Sans-serif
headings and 19px desktop body text establish clear hierarchy; monospace is used
only for genuine code/model names. The static pipeline remains dependency-free.

DESIGN_VARIANCE 6, MOTION_INTENSITY 2, VISUAL_DENSITY 2. Restraint is deliberate:
no entrance effects, fake dashboard, carousel, playable task or perpetual motion.

## Four editorial chapters

1. **The rule is part of the task.** The code separates shuffled positions from
   target order. A static notation diagram exposes that distinction. Constructive
   division explains how a known relationship becomes a missing-part problem.
2. **A score answers a specific question.** Time and correct-answer count are
   separate measures. A short research note distinguishes practiced performance
   from transfer, identifies Owen et al. as a separate study, and links the original.
3. **A process can become data.** A static event model explains layout, click
   events, pointer samples and interpolation. Ordinary ascending replay is scoped
   honestly; the current clock distinction is optional reading, not an accuracy claim.
4. **A record belongs somewhere.** The browser-origin persistence model and its
   practical boundary are explained without claiming cloud backup or cross-device sync.

Each chapter gives the reader something beyond a feature description. Citations
sit next to the relevant claims. The page is not a literature review, game tutorial
or medical page. Native timing, touch boundaries, haptics and archive policy extend the same argument, rather than forming a second hero or repeated feature catalogue.

## Preservation and engineering

- Canonical/language metadata, approved signature/icon, family links, App URL,
  source and local-running links remain intact.
- `#games`, `#demo`, `#use`, `#screens` and `#start` remain valid deep links with
  useful reading destinations. Direct `#start` opens the local-running disclosure.
- Only `landing.css` and the tiny deep-link `landing.js` are loaded for the new
  composition. The old game demo script is not referenced.
- There are no buttons, inputs, selects, canvases or App-data requests in the
  narrative. Ordinary links and native reading disclosures are the only interactions.
- Header geometry, a single-column phone layout and reserved image dimensions
  avoid overflow and layout instability. The opening asset has high fetch priority.
- CSS/JS filenames carry content hashes; native focus outlines, semantic headings,
  source links, image alt text and reduced-motion preference are respected.
- Collected screenshot/GIF sources remain in `ASSET-INVENTORY.md`; preserving
  provenance does not require showing all those assets in the narrative.

## Validation

- `python3 site/build.py`: English and Chinese outputs build successfully.
- `node --check site/landing.js` and `git diff --check`: pass.
- Static parsing confirms exactly one content image and zero practice controls
  per language, one H1, unique IDs and valid local resources/anchors.
- Coordinator accepted the final editorial page at 1440px desktop and 390px
  mobile, including Chinese dark mode: zero horizontal overflow, no broken
  images, and the English mobile primary action ends at 428px. Hero and the
  first knowledge chapter were visually reviewed. The earlier practice-led
  draft's interaction checks are **superseded**, not final-layout evidence.
- The dedicated browser command earlier failed before process creation because
  automatic approval review timed out; this agent created no browser task/runtime.
- Lighthouse is not installed; no performance score is claimed.

No application behavior, dependencies, environment values, user practice history
or native iOS files changed. Publication is now authorized for the unified site after local acceptance; application code remains untouched.


## Canonical product consolidation

One opening image and one primary Open web app action remain. A quieter iOS
source/Xcode entry is visible beside it; header Web/iOS anchors remain visible
at phone widths. Local family-footer API links also target the consolidated Tarot #api section. The brand says Brain without a WEB badge. Native lifecycle
belongs with honest measurement (`#ios`), touch boundaries with event replay
(`#ios-replay`), and atomic files with browser storage. Haptic/audio detail is
optional reading. `#ios-start` opens the shared source disclosure automatically.
No generated link points to the retired native Pages host. Native source links
are pinned; the build reads no sibling files. The four-chapter structure remains.

Own isolated browser acceptance, task41, 2026-12-02: EN and ZH at 1440/390/320,
reduced motion throughout and Chinese dark mode, all have zero horizontal
overflow, no broken images, one content image, all local anchors present, and
native source disclosure opened correctly. English light/Chinese dark 390px
screenshots visually inspected. User tabs were not selected or changed.

Keyboard Enter on the header iOS link reached #ios at 40px from the viewport top;
#ios-replay reached the same reading margin. Reduced-motion scroll is auto.
Desktop dark opening and native replay chapter were also visually inspected.
