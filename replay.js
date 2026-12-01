"use strict";

const $ = (id) => document.getElementById(id);
const item = $("item");
const framing = $("framing");
const rep = $("rep");
const conditions = $("conditions");
const cards = $("option-cards");
const receipt = $("receipt");
let archive;
let activeTrial;

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function option(value, label) {
  const node = element("option", label);
  node.value = value;
  return node;
}

function offer(description, letter) {
  const button = element("button", undefined, "card");
  button.type = "button";
  button.dataset.letter = letter;
  const title = element("span", undefined, "card-top");
  title.append(element("span", letter, "letter"), element("span", "Select offer", "tag"));
  const warning = activeTrial.condition === "cue" && activeTrial.focal === letter
    ? description.match(/ \[([^\]]+)\]$/)
    : null;
  const name = (warning ? description.slice(0, warning.index) : description).replace(/^Option [AB]: /, "");
  button.append(title, element("span", name, "card-label"));
  if (warning) button.append(element("span", warning[1], "stock"));
  button.addEventListener("click", () => {
    if (receipt.hidden) reveal(letter);
  });
  return button;
}

function renderTrial(preferredRep = rep.value) {
  const activeCondition = conditions.querySelector("input:checked").value;
  const rows = archive.records
    .filter((row) => row.item === item.value && row.condition === activeCondition && row.framing === framing.value)
    .sort((a, b) => a.rep - b.rep);
  rep.replaceChildren(...rows.map((row) => option(row.rep, row.rep + 1)));
  activeTrial = rows.find((row) => String(row.rep) === String(preferredRep)) ?? rows[0];
  rep.value = activeTrial.rep;
  receipt.hidden = true;
  $("before-reveal").hidden = false;
  cards.replaceChildren(...activeTrial.options.map((description, index) => offer(description, "AB"[index])));
}

function reveal(visitorChoice) {
  const modelChoice = activeTrial.choice;
  $("verdict").textContent = visitorChoice
    ? (visitorChoice === modelChoice ? "You picked the same offer." : "You picked different offers.")
    : `The model picked offer ${modelChoice}.`;
  $("verdict-detail").textContent = visitorChoice ? `You picked ${visitorChoice}. The model picked ${modelChoice}.` : "";
  $("verdict-detail").hidden = !visitorChoice;
  $("reason").textContent = activeTrial.reason ? `“${activeTrial.reason}”` : "No reason recorded.";
  $("trial-meta").textContent = `${archive.model} · Trial ID ${activeTrial.trial}`;
  for (const card of cards.querySelectorAll(".card")) {
    const chosen = card.dataset.letter === modelChoice;
    const yours = card.dataset.letter === visitorChoice;
    const labels = [chosen ? "Model’s pick" : "", yours ? "Your pick" : ""].filter(Boolean);
    card.querySelector(".tag").textContent = labels.join(" · ");
    card.classList.toggle("selected", chosen);
    card.setAttribute("aria-disabled", "true");
  }
  $("before-reveal").hidden = true;
  receipt.hidden = false;
  receipt.focus({ preventScroll: true });
}

function bar(label, picked, count, warning) {
  const row = element("div");
  const title = element("div", undefined, "bar-heading");
  const caption = element("span", label, "bar-caption");
  caption.append(element("span", `${picked} of ${count} choices`, "bar-count"));
  title.append(caption, element("strong", `${Math.round(picked / count * 100)}%`, warning ? "warning-value" : ""));
  const track = element("div", undefined, "track");
  track.setAttribute("aria-hidden", "true");
  const fill = element("span", undefined, warning ? "warning" : "");
  fill.style.width = `${picked / count * 100}%`;
  track.append(fill);
  row.append(title, track);
  return row;
}

function renderResults() {
  const summary = archive.results.find((row) => row.framing === framing.value);
  $("results-subtitle").textContent = framing.selectedOptions[0].textContent;
  const { cue, control } = summary.conditions;
  $("bars").replaceChildren(
    bar("With a stock warning", cue.choices.cued, cue.valid, true),
    bar("Without a stock warning", control.choices.cued, control.valid, false)
  );
  const format = (value) => (100 * value).toFixed(1).replace("-", "−");
  $("difference").textContent = `${format(summary.estimate)} percentage points (95% interval ${summary.ci.map(format).join(" to ")})`;
  const controls = archive.records.filter((row) => row.condition === "control" && row.framing === framing.value);
  const first = controls.filter((row) => row.choice === "A").length;
  $("order-effect").textContent = `With no warning, the model chose the first-listed offer in ${first} of ${controls.length} trials.`;
}

function shuffleTrial() {
  const choices = archive.records.filter((row) => row.trial !== activeTrial.trial || row.framing !== activeTrial.framing);
  const next = choices[Math.floor(Math.random() * choices.length)];
  item.value = next.item;
  framing.value = next.framing;
  conditions.querySelector(`input[value="${next.condition}"]`).checked = true;
  renderTrial(next.rep);
  renderResults();
}

async function init() {
  try {
    const response = await fetch("./replay-data.json");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    archive = await response.json();
    const items = Array.from(new Set(archive.records.map((row) => row.item))).sort();
    item.replaceChildren(...items.map((name) => option(name, name[0].toUpperCase() + name.slice(1))));
    const preferred = items.find((name) => name.includes("water bottle"));
    if (preferred) item.value = preferred;
    for (const control of [item, framing, rep, conditions, $("shuffle")]) control.disabled = false;
    for (const control of [item, rep, conditions]) control.addEventListener("change", () => renderTrial());
    framing.addEventListener("change", () => {
      renderTrial();
      renderResults();
    });
    $("reveal").addEventListener("click", () => reveal(null));
    $("shuffle").addEventListener("click", shuffleTrial);
    $("next-trial").addEventListener("click", () => {
      const index = (rep.selectedIndex + 1) % rep.options.length;
      renderTrial(rep.options[index].value);
      cards.querySelector("button").focus({ preventScroll: true });
    });
    renderTrial();
    renderResults();
    $("trial").hidden = false;
    $("load-message").hidden = true;
  } catch (error) {
    $("load-message").textContent = "Could not load the recorded choices. Reload or open the data link below.";
    console.error(error);
  }
}

init();
