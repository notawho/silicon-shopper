# Launch Rehearsal

A founder brings a decision with two feasible versions. The workbench records what the founder expects, what each checkpoint predicts and what customer action could settle the disagreement. It opens with a freelance designer's revision tracker. All model replies are tied to that example. Edited briefs can be downloaded.

## Use the workbench

Open launch-rehearsal.html, edit the decision brief, and define one primary action and its denominator. Under Try the example, walk through paste-first and sample-first onboarding. Under Field results, record a forecast before looking at model forecasts when comparing against your own judgment. Local records can be cleared or changed by the browser owner. For a study, independently timestamp the forecast and analysis plan. The field pane accepts aggregate outcomes from an independently run randomized experiment. The workbench does not collect traffic.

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

The opening view pairs the revision tracker example graph with its workbench. Select any node to inspect its source and connections. Replay comparison runs the same twelve scenarios under two stated first-use assumptions. Adjust switching assumptions opens the detailed controls. Research tools contains the editable brief, customer study runner, recorded forecasts and field results.
