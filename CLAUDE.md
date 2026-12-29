# AstroEngr 445: Public (Student-Facing) Repo

This file guides Claude Code (claude.ai/code) in this repository.

This is the **student-facing** repo for AstroEngr 445, Spacecraft Attitude Dynamics and Control: `usafa-dfas/astro-445-public`. Everything here is visible to students and to anyone on the internet, in the repo and on its website, https://usafa-dfas.github.io/astro-445-public/.

A private sibling repo, `../astro-445-instructor-only`, holds solutions, quizzes, exams, and grading material. It may or may not be added to your session.

## Everything here is public
- Never add solutions, answer keys, final answers to graded work, quiz or exam content, rubrics, or grading notes, even partially or as "hints." That includes the apps, their presets, and code comments. One exception is approved: the "Show a solution" checkbox in `lqr-tuning-lab` stays.
- If you can see `../astro-445-instructor-only`, use it only to check consistency. Do not copy from it.
- Git history is permanent, and every branch is public: assume anything pushed here is seen by students forever.
- Before committing, stage your changes and run `python 09_tools/check_public.py`.
- Before finishing a task, list every file you changed so I can review it.

## Layout

| Path | Holds |
|---|---|
| `01_course-info/` | Released syllabus and policies |
| `02_course-library/` | Reading list and links. Link to copyrighted books, never commit them |
| `03_lesson_material/` | `L12_principal-axes/L12_notes.pdf`: finished student lesson notes |
| `04_homework-and-skills-review/` | `HW12/HW12.pdf`, `SR01/SR01.pdf` |
| `06_project-guidance/` | `SatSim/`, `FinalProject/`: handouts and the starter Simulink files |
| `07_lesson-apps/` | README linking to the apps. The apps themselves stay in their own folders at the repo root |
| `09_tools/` | `check_public.py`, the leak check, and `lesson_overviews/`, which builds the overview in each app |
| `guide/` | "How to use the lesson apps": the tutorial page, also the hands-on part of Lesson A1 |
| `index.html`, `<app-name>/` | The lesson apps and their menu. **Never move or rename these**: students use their web addresses |

The instructor-only repo mirrors these folders by number and uses the same item IDs. Keep IDs stable. Lesson and homework IDs use the syllabus's own numbers. From Lesson 22 on, a homework's number is not its lesson's number (Homework 21 is assigned on Lesson 22). There is no 05 (no labs) or 08 (no data sets).

## Course facts
- **Course:** AstroEngr 445, Spacecraft Attitude Dynamics and Control, Department of Astronautics, USAF Academy. Built to the Fall 2026 syllabus: 41 lessons of 50 minutes.
- **Goal:** students learn to design spacecraft attitude control systems that meet stability, speed, and accuracy requirements.
- **Audience:** cadets in the Astronautics major.
- **Prerequisite knowledge:** AstroEngr 321 (orbital motion), dynamics, linear control system analysis and design, and linear algebra. The ungraded Skills Review covers it.
- **Units:** Block 1, Rotational Kinematics (Lessons 1-9). Block 2, Satellite Attitude Dynamics (Lessons 10-21). Block 3, Satellite Attitude Control (Lessons 22-41).
- **Texts:** Hughes, *Spacecraft Attitude Dynamics* (required, and the authority for notation); Nise, *Control Systems Engineering* (required); Yang, *Spacecraft Modeling, Attitude Determination, and Control* (optional). All three are copyrighted: never commit them.
- **Student software:** MATLAB and Simulink with the Control System Toolbox, Aerospace Toolbox and Blockset, and MATLAB Mobile. LaTeX is encouraged for project reports.
- **Notation:** frame `F_A` (uppercase subscript); vectors with an overbar; `C_{B/A}` maps A components into B; skew matrix `[v_A^×]`; a column matrix always carries a frame subscript.

## Writing for students
- Clear, direct explanations; define symbols when first used.
- Keep notation consistent across lessons, homework, projects, and apps.
- Worked examples in lessons are fine; they must not duplicate a homework, quiz, or exam problem.
- Never name a quiz or exam problem in student material ("this is on GR 2").
- Keep code simple and well commented.

## Working with PowerPoint and Word files

Edit a copy unless I say to overwrite.

### Reading
- Never guess at a file's contents. Extract the text first: `markitdown file.pptx` (include slide numbers and speaker notes) or `pandoc file.docx -t markdown`.
- Text extraction loses equations, figures, and layout. When those matter, render and look: `soffice --headless --convert-to pdf file.pptx`.
- Many of this course's Word files hold equations as legacy Equation Editor objects or pasted images, which text extraction drops completely. Never treat a gap in extracted text as a gap in the document.
- If a tool is missing, install it rather than working around it.

### Editing .pptx
- I edit decks by hand. Start from the latest version on main and never rebuild over my edits.
- Use python-pptx within the deck's existing theme and layouts. Don't add slide masters.
- If text doesn't fit, split the slide or ask me; don't shrink the font.
- Preserve speaker notes, animations, and transitions. Don't delete or reorder slides unless I ask.
- Render the deck and check every changed slide for overflow, overlap, and broken equations or images. LibreOffice opens files that PowerPoint rejects, so also ask me to open the deck in PowerPoint.
- End with a slide-by-slide summary, and update references to slide numbers elsewhere.

### Editing .docx
- Use tracked changes where practical. Preserve styles and equation objects.
- Keep equation and figure numbering and cross-references consistent.
- Before publishing a student version, accept all changes and remove comments.

## Git
- Never commit files from `../astro-445-instructor-only`.
- GitHub Pages serves this repo directly from `main` / root (`.nojekyll` disables Jekyll). Merging to `main` updates the site; there is no publish workflow.

# Lesson app development

## What the apps are

Interactive lecture apps for AstroEngr 445 (spacecraft attitude dynamics). There is no build, package manager, linter, or test suite: every app is one self-contained `index.html` with inline CSS and JS.

- Root `index.html` is the menu. Each app is a card (`<a class="card">`) linking to its folder.
- Each app lives in `<app-name>/index.html` (`vector-frame-explorer`, `attitude-parameter-explorer`, `gimbal-lock-explorer`, `rotating-frame-explorer`, `attitude-propagation-explorer`, `rigid-body-motion-explorer`, `angular-momentum-explorer`, `spacecraft-inertia-builder`, `principal-axes-explorer`, `euler-equation-explorer`, `constants-of-motion-explorer`, `coning-motion-explorer`, `polhode-explorer`, `attitude-sensor-tour`, `star-tracker-explorer`, `attitude-actuator-explorer`, `spinning-top-explorer`, `misaligned-burn-simulator`, `nutation-damping-explorer`, `gyrostat-explorer`, `momentum-precession-explorer`, `gravity-gradient-explorer`, `libration-capture-explorer`, `reaction-wheel-dynamics-explorer`, `linearization-explorer`, `lqr-design-explorer`, `lqr-tuning-lab`, `thruster-phase-plane`, `limit-cycle-explorer`).

## Running the apps

Lesson labels in the apps, the menu and the guide use the Spring 2027 designators: a block letter and the lesson within the block (C5 is Lesson 26 of the 41).

Open the file in a browser, or serve the repo root to test relative links: `python3 -m http.server 8000` and visit `http://localhost:8000/`. Apps need internet access, because Three.js and fonts come from CDNs.

To check something by hand, use the debug handle each app exposes in the console: `window.__vec`, `window.__att`, `window.__gimbal`, `window.__rot`, `window.__prop`, `window.__rigid`, `window.__mom`, `window.__inertia`, `window.__princ`, `window.__euler`, `window.__const`, `window.__cone`, `window.__polhode`, `window.__sens`, `window.__star`, `window.__act`, `window.__top`, `window.__burn`, `window.__damp`, `window.__gyro`, `window.__prec`, `window.__gg`, `window.__lib`, `window.__rw`, `window.__lin`, `window.__lqr`, `window.__tune`, `window.__phase`, `window.__lc`. Depending on the app, it holds the state object `S`, the integrator state `Y`, `rebuild`, `applyPreset`, `advance`, analysis results, and history buffers. Use it to drive the sim and check invariants, for example from Playwright, which has Chromium preinstalled here. If the CDNs are blocked in a cloud container, `registry.npmjs.org` may still be reachable: fetch `three-0.147.0.tgz` and answer the jsDelivr URLs from it with `page.route`.

## Adding a lesson app

1. Create `<name>/index.html`.
2. Write `09_tools/lesson_overviews/overviews/<name>.html` and run `build.py`. Add an `O` row to the app's Shortcuts list.
3. Copy an `<a class="card">` block into its Block in the root `index.html` and update its href, topic, title, description and `.eqn` line.
4. Add the app to the table in `07_lesson-apps/README.md` and to the list above.

## Lesson overviews

Every app opens with a lesson overview that follows the lesson notes: the question and big idea, the ideas and equations, what is on the screen, steps to try (predict, then watch), and a short self-check.

- The text is in `09_tools/lesson_overviews/overviews/<app-name>.html`. The shared code is in `lesson.css` and `lesson.js` beside it. `build.py` puts all three into each app between `<lesson:...>` markers. Never edit between the markers. Edit the source, run `python3 09_tools/lesson_overviews/build.py` (it needs pandoc), and commit the result. `build.py --check` reports apps that are out of date.
- Step actions name controls by id or CSS selector, so renaming a preset or an input can break a step. After changing controls, load each step and look at the console: a step that finds nothing prints a warning.
- Check every number in a step against the running app, and compare the self-check questions with the graded work in the private repo before publishing. No homework, quiz or exam problem may appear, even reworded.
- `?step=2` opens an app at step 2, paused. `?overview=0` skips the overview. The `O` key is reserved for it in every app, so apps must not use `O`.
- `guide/index.html` is edited by hand. Its screenshots, `layout-light.webp` and `layout-dark.webp`, show the Gyrostat Explorer at 1600 × 950.

## Shared app architecture

The apps were written to one template. When you add or change an app, follow the same structure and conventions. The JS sits in a single IIFE, split into `/* ==== */` banner sections in this order: Utilities → Physics → State → 3D scene → Time-history plot (2D canvas) → Readouts → Rebuild pipeline → Inputs → Boot.

- **Dependencies:** Three.js pinned at `three@0.147.0` (the global `THREE` build plus `examples/js/controls/OrbitControls.js`) from jsDelivr. Fonts are Barlow Semi Condensed (UI), STIX Two Text (math) and IBM Plex Mono (numbers) from Google Fonts. Keep the same version pins across apps.
- **Theming:** colors are CSS custom properties on `:root`, with a dark set under `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) }` and again under `:root[data-theme="dark"]`, plus a `--scheme` variable. The theme button toggles `data-theme`. JS reads the colors via `readColors()`, which lists the variable names, and `applyTheme()` pushes them into Three.js materials. A `MutationObserver` on `data-theme` and the media-query listener call `applyTheme()`. A new color needs a light value, a dark value, and an entry in `readColors()`.
- **State and pipeline:** a single state object `S` holds the parameters and UI toggles. In the dynamics apps, `rebuild()` recomputes the derived/analytic quantities, resets the integrator state `Y` (a `Float64Array`; quaternion + body rates in the top and burn apps; in polhode `rk4` packs ω and the attitude quaternion `S.q` into a 7-element array), clears the ring buffers and history, and refreshes the static and live readouts. Call it after any parameter change. Presets go through `applyPreset(name)`. The Attitude Parameter Explorer stores the attitude as one unit quaternion `S.q`; `setTarget(from)` takes the panel that changed and recomputes every other panel from `S.q`.
- **Integration:** fixed-step RK4 (`deriv`, `rk4`). `advance(dt)` substeps with a step size picked in `rebuild()` from the system's rates. The Attitude Actuator Explorer instead keeps one state object per lane (`__act.lanes()`), and each lane steps at its own size (`laneStep`) up to the next history sample. The trails are ring buffers (`TRAIL_MAX`). The time history goes to preallocated `Float32Array` buffers (`HCAP`) at a sampling interval of its own.
- **Analytic side:** each app computes closed-form results next to the numerical sim: polhode classification and period via elliptic K, top turning points and nutation period, burn epicycloid and cones. These drive the readouts, regime cards and reference lines. Keep them consistent with the dynamics in `deriv`.
- **Render loop:** `frame()` via `requestAnimationFrame`. Each frame it advances by real dt × `S.speed`, updates the 3D scene, and redraws the 2D canvas plot. The readouts update at about 10 Hz.
- **Robustness:** `initGL()` runs in a try/catch. On failure `G = null` and a `.glfail` message appears, and the plots and analysis must still work. Guard 3D code with `if (G)` (or `HAS3D`). The apps respect `prefers-reduced-motion` and coarse pointers, and support fullscreen and keyboard shortcuts (space play/pause, r reset, f fit, 0/t/s views, o lesson overview).
- **Number formatting:** shared helpers `fx`, `fs`, `sci`, `fg` use a true minus sign `−` and superscript exponents. Use them rather than `toFixed` in readouts.
