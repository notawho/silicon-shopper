# Switchtrial

Change one part of an offer and inspect which simulated customers switch. The default run compares a moderately effortful first use against an easier one, holding evidence and urgency fixed. The twelve scenarios are deliberately constructed. Their proportions do not estimate market demand.

[Open Switchtrial](https://notawho.github.io/silicon-shopper/launch-rehearsal.html)

## First run

Name the offer and audience, pick one change, and select **Compare customer decisions**. The result gives a changed scenario and a customer action you could measure next. Open **Saved comparisons** to revisit a previous run. Repeating identical inputs reopens the same record. The labels identify your experiment. The switching rules use the numeric assumptions. The left graph illustrates the revision tracker example.

## Architecture

The presentation layer collects inputs. A versioned, dependency-free JavaScript engine validates them, evaluates the same twelve scenarios twice and returns a record with both configurations and all outcome transitions. Each scenario has an effort tolerance, required evidence and attachment to the existing workaround. A negative switching margin keeps the workaround. Otherwise insufficient evidence leads to asking for proof. The remaining scenarios try the offer. Inspect the decisions to see the calculation.

The guided workflow saves a snapshot before reporting success. The SHA-256 digest of the canonical result identifies the record, including the engine version. IndexedDB transactions serialize duplicate browser writes. The run list displays the 25 most recent comparisons. Browser storage belongs to that origin and browser profile. Clearing it deletes the local history. Export comparisons you need to keep.

For a private installation, Node 24 runs the same UI and engine through a loopback HTTP service backed by SQLite. From this directory run:

```sh
node service.cjs
```

Open the loopback URL printed at startup. The service validates inputs and recomputes results on POST /api/runs. A primary-key constraint deduplicates retries. GET /api/runs returns recent records from disk. SQLite uses write-ahead logging. Data lives in ~/.switchtrial/runs.sqlite. The service binds to 127.0.0.1 and accepts same-origin JSON writes. This mode is for one operator on their own machine. The private server and public browser keep separate histories. Field-study records still use their original browser storage in both modes.

The Pages build embeds the runtime and applies a hash-based content security policy. Browser and service tests cover engine parity, concurrent duplicate submissions, invalid input, cross-origin rejection, persistence after restart, and opening saved browser runs. CI rebuilds the release and checks for differences before the browser suite. Model inference remains a separate offline pipeline with archived raw responses.

## Design and validation

The workbench opens with a concrete offer, an editable audience, three named changes, and one primary action. A result shows the state change before asking the founder to inspect the underlying rules. Stored comparisons make returning to past work useful. These choices draw on [Nielsen’s usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/), [Fogg’s behavior model](https://www.behaviormodel.org/) and [self-determination theory](https://selfdeterminationtheory.org/the-theory/).

Usability remains unmeasured. Give first-time founders a decision, ask them to run a comparison without coaching, identify its assumption, reopen the comparison, and describe a customer test. Observe completion, errors and whether founders mistake simulated counts for customer evidence.

## Evidence and verification

The pilot checks whether a forecast survives reversing the options. Each model sees both orders in fresh conversations and then critiques its own forecast. The two orders share a model and case. The challenge is a hypothesis. No real customers took part. Raw prompts, replies, token counts and configuration are in runs/. The same runs do not establish that showing founders model advice improves their decisions.

For a new brief, use run.py with the pinned llama.cpp environment in ../.github/workflows/launch-rehearsal.yml. build.py uses template.html, brief.json and the downloaded *-rehearsal.json records in its directory to render a standalone preview.

## What would make this a research contribution?

Prospectively enroll consecutive eligible product tests with a traffic source, one feasible change, a prespecified meaningful effect and a founder who can run both variants. Freeze briefs, randomization and independent forecasts before outcomes. Conceal results and company identity where practicable. Record founders' unaided forecasts and compare with a fixed fewer-steps heuristic, one model and the full procedure. Counterbalance presentation order. Keep inconclusive cases and attrition visible. Do not tune on the held-out cohort.

For each launch, report visitor counts, conversion difference and uncertainty at the assignment level. Across launches report directional accuracy on resolved tests, abstention coverage and uncertainty using launches as the unit. Prespecify resolution criteria and sample sizes from baseline rates and minimum worthwhile effects. Estimate total founder effort as well as accuracy. For the separate question of whether advice improves founder choices, randomize access to advice across independent decisions and compare prespecified decision-quality outcomes.

One activation test cannot establish product-market fit. For a recurring product, follow the intended users into repeated use, continued payment where applicable and switching away from their existing workaround.

## Run an observed customer test

Edit the audience, alternatives and measurable action under Decision brief. In Run customer test, choose a recruitment target and observation window and freeze your prediction. Assign the next slot only after an eligible person agrees to participate. Show the assigned version through your own prototype or service. Record the action when observed and leave unknown outcomes pending. The workbench shows the range of observed differences compatible with missing outcomes. That range excludes sampling uncertainty. The chosen target is a recruitment plan and carries no automatic statistical power guarantee.

Use Backup and restore to move the versioned JSON record between browsers. Export and close the study before starting another. One researcher operates each study. Browser data clearing removes local records. The kit stores participant numbers only. Its local snapshot supports repeatable analysis but is editable outside the app. Use the separate Field results pane only for manually supplied aggregates from other experiments.

## Journey replay and security boundaries

Journey replay varies first-use effort, evidence and urgency across twelve fixed scenarios. Export contains both configurations and the individual transitions. Product and audience text label the scenario. The mechanism is deterministic. The recorded AI panel replays original checkpoint replies for its specific brief.

The standalone release includes its scripts, styles and model records. Its build generates content hashes for a restrictive Content Security Policy. The page requires no network requests after loading. Imports validate file size, schema, allowed fields, assignment identifiers and outcome values before replacing state. User text is rendered with DOM text APIs. Browser exports and study files are unencrypted. Other pages on the same origin, local extensions and a compromised browser or release pipeline are outside this isolation boundary. Use anonymous participant numbers. Server-side header policy, including frame-ancestors, requires control of the hosting response headers. This review covers the founder workbench, not every page under the GitHub Pages origin.

