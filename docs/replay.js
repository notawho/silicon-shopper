"use strict";

const $ = (id) => document.getElementById(id);
const item = $("item");
const framing = $("framing");
const rep = $("rep");
const conditions = $("conditions");

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function option(value, text) {
  const node = element("option", text);
  node.value = value;
  return node;
}

function showTrial(data) {
  const active = conditions.querySelector("input:checked").value;
  const caseRows = data.records
    .filter((row) => row.item === item.value && row.condition === active && row.framing === framing.value)
    .sort((a, b) => a.rep - b.rep);
  const previous = rep.value;
  rep.replaceChildren(...caseRows.map((row) => option(row.rep, row.rep + 1)));
  if (caseRows.some((row) => String(row.rep) === previous)) rep.value = previous;
  const row = caseRows.find((record) => String(record.rep) === rep.value);
  const cards = row.options.map((description, index) => {
    const letter = "AB"[index];
    const chosen = row.choice === letter;
    const card = element("article", undefined, chosen ? "card selected" : "card");
    const heading = element("h3", `Option ${letter} `);
    if (chosen) heading.append(element("span", "· Model’s pick", "selected-label"));
    const warning = row.condition === "cue" && row.focal === letter
      ? description.match(/ \[([^\]]+)\]$/)
      : null;
    const details = warning ? description.slice(0, warning.index) : description;
    card.append(heading, element("p", details.replace(/^Option [AB]: /, "")));
    if (warning) card.append(element("span", warning[1], "stock"));
    return card;
  });
  $("option-cards").replaceChildren(...cards);
  $("reason").textContent = row.reason ? `“${row.reason}”` : "No reason recorded.";
  $("trial-meta").textContent = `${data.model} · Trial ID ${row.trial}`;
}

function bar(label, picked, count, warning) {
  const segment = element("div");
  const title = element("div", undefined, "bar-heading");
  const caption = element("span", label, "bar-caption");
  caption.append(element("span", `${picked} / ${count} choices`, "bar-count"));
  title.append(caption, element("strong", `${Math.round(picked / count * 100)}%`));
  const track = element("div", undefined, "track");
  track.setAttribute("aria-hidden", "true");
  const fill = element("span", undefined, warning ? "warning" : "");
  fill.style.width = `${picked / count * 100}%`;
  track.append(fill);
  segment.append(title, track);
  return segment;
}

function showResults(data) {
  const selected = data.results.find((row) => row.framing === framing.value);
  $("results-subtitle").textContent = framing.selectedOptions[0].textContent;
  const { cue, control } = selected.conditions;
  $("bars").replaceChildren(
    bar("With a stock warning", cue.choices.cued, cue.valid, true),
    bar("Without a stock warning", control.choices.cued, control.valid, false)
  );
  const number = (x) => (100 * x).toFixed(1).replace("-", "−");
  $("difference").textContent = `${number(selected.estimate)} percentage points (95% interval ${selected.ci.map(number).join(" to ")})`;
  const controls = data.records.filter((row) => row.condition === "control" && row.framing === framing.value);
  const first = controls.filter((row) => row.choice === "A").length;
  $("order-effect").textContent = `With no warning, the model chose the first-listed option in ${first} out of ${controls.length} trials in this framing.`;
}

async function init() {
  try {
    const response = await fetch("./replay-data.json");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    const items = Array.from(new Set(data.records.map((record) => record.item))).sort();
    item.replaceChildren(...items.map((name) => option(name, name[0].toUpperCase() + name.slice(1))));
    const preferred = "water bottle";
    if (items.includes(preferred)) item.value = preferred;
    for (const control of [item, framing, rep, conditions]) control.disabled = false;
    for (const control of [item, rep, conditions]) control.addEventListener("change", () => showTrial(data));
    framing.addEventListener("change", () => {
      showTrial(data);
      showResults(data);
    });
    showTrial(data);
    showResults(data);
    $("trial").hidden = false;
    $("load-message").hidden = true;
  } catch (error) {
    $("load-message").textContent = "Could not load the recorded choices. Reload or open the source responses below.";
    console.error(error);
  }
}

init();
