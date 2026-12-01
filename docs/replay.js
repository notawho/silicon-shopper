"use strict";

const $ = (id) => document.getElementById(id);
const items = $("item");
const framing = $("framing");
const conditions = $("conditions");
const cards = $("option-cards");
const scanner = $("scanner");
const receipt = $("receipt");
const products = {
  "steel water bottle (1 litre)": ["Water bottle", "bottle"],
  "LED desk lamp": ["Desk lamp", "lamp"],
  "USB-C fast charger (33W)": ["USB-C charger", "charger"],
  "air fryer (4 litres)": ["Air fryer", "fryer"],
  "ceramic coffee mug set (4)": ["Coffee mugs", "mugs"],
  "cotton bedsheet (double)": ["Bedsheets", "sheets"],
  "electric toothbrush": ["Toothbrush", "toothbrush"],
  "phone stand": ["Phone stand", "stand"],
  "wireless mouse": ["Mouse", "mouse"],
  "yoga mat (6 mm)": ["Yoga mat", "mat"]
};
let archive;
let rounds;
let activeTrial;
let draggedLetter;

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function ticked(fieldset) {
  return fieldset.querySelector("input:checked").value;
}

function productImage(item, thumbnail) {
  const img = element("img");
  img.src = "./assets/" + products[item][1] + ".webp";
  img.alt = "";
  img.draggable = false;
  if (thumbnail) img.loading = "lazy";
  return img;
}

function offer(description, letter) {
  const button = element("button", undefined, "card");
  button.type = "button";
  button.dataset.letter = letter;
  button.draggable = true;
  const visual = element("span", undefined, "product-view");
  const orbit = element("span", undefined, "pedestal");
  const warning = description.match(/ \[([^\]]+)\]$/);
  const clean = (warning ? description.slice(0, warning.index) : description).replace(/^Option [AB]: /, "");
  const [name, details] = clean.split(" - ", 2);
  const priceStart = details.lastIndexOf(", price ");
  visual.append(orbit, productImage(activeTrial.item, false), element("span", letter, "letter"));
  if (warning) visual.append(element("span", warning[1], "stock"));
  const caption = element("span", undefined, "card-caption");
  const title = element("span", undefined, "card-title");
  caption.append(title, element("span", details.slice(0, priceStart), "specs"), element("span", "Scan offer " + letter + " →", "tag"));
  title.append(element("strong", name), element("strong", details.slice(priceStart + 8), "price"));
  button.append(visual, caption);
  button.addEventListener("click", () => reveal(letter));
  button.addEventListener("dragstart", (event) => {
    draggedLetter = letter;
    event.dataTransfer.setData("text/plain", letter);
    event.dataTransfer.effectAllowed = "copy";
    scanner.classList.add("drop-target");
    $("scanner-status").textContent = "Drop to scan";
  });
  button.addEventListener("dragend", resetDrag);
  if (matchMedia("(hover: hover) and (prefers-reduced-motion: no-preference)").matches) {
    button.addEventListener("pointermove", (event) => {
      const box = visual.getBoundingClientRect();
      button.style.setProperty("--turn", (8 * (event.clientX - box.left) / box.width - 4) + "deg");
    });
    button.addEventListener("pointerleave", () => button.style.removeProperty("--turn"));
  }
  return button;
}

function resetDrag() {
  draggedLetter = undefined;
  scanner.classList.remove("drop-target");
  if (receipt.hidden) $("scanner-status").textContent = "Ready to scan";
}

function renderTrial(product, number = 0) {
  rounds = archive.records.filter((row) =>
    row.item === product && row.condition === ticked(conditions) && row.framing === ticked(framing)
  ).sort((a, b) => a.rep - b.rep);
  activeTrial = rounds.find((row) => row.rep === number) ?? rounds[0];
  receipt.hidden = true;
  scanner.classList.remove("scanned");
  $("reveal").hidden = false;
  $("advance").hidden = true;
  resetDrag();
  $("round").textContent = (rounds.indexOf(activeTrial) + 1) + " / " + rounds.length;
  $("scenario").textContent = activeTrial.item;
  for (const button of items.children) {
    button.setAttribute("aria-pressed", String(button.dataset.item === product));
  }
  cards.querySelectorAll(".card").forEach((card) => card.remove());
  cards.append(...activeTrial.options.map((description, index) => offer(description, "AB"[index])));
}

function reveal(visitorChoice) {
  if (!receipt.hidden) return;
  const modelChoice = activeTrial.choice;
  $("verdict").textContent = visitorChoice
    ? (visitorChoice === modelChoice ? "You picked the same offer." : "You picked different offers.")
    : `The model picked offer ${modelChoice}.`;
  $("verdict-detail").textContent = visitorChoice ? `You picked ${visitorChoice}. The model picked ${modelChoice}.` : "";
  $("reason").textContent = activeTrial.reason ? `“${activeTrial.reason}”` : "No reason recorded.";
  $("trial-meta").textContent = `${archive.model} · Trial ID ${activeTrial.trial}`;
  for (const card of cards.querySelectorAll(".card")) {
    const chosen = card.dataset.letter === modelChoice;
    const yours = card.dataset.letter === visitorChoice;
    const labels = [chosen ? "AI’s pick" : "", yours ? "Your pick" : ""].filter(Boolean);
    card.querySelector(".tag").textContent = labels.join(" + ") || "Passed over";
    card.classList.toggle("selected", chosen);
    card.classList.toggle("yours", yours);
    card.setAttribute("aria-disabled", "true");
    card.draggable = false;
  }
  $("scanner-status").textContent = "AI picked " + modelChoice;
  scanner.classList.add("scanned");
  $("reveal").hidden = true;
  $("advance").hidden = false;
  receipt.hidden = false;
  receipt.focus({ preventScroll: true });
}

function dotPlot(label, picked, count, warning) {
  const row = element("div", undefined, "dot-row");
  const title = element("div", undefined, "bar-heading");
  const caption = element("span", label);
  caption.append(element("small", `${picked} of ${count} choices`));
  title.append(caption, element("strong", `${Math.round(picked / count * 100)}%`));
  const dots = element("div", undefined, "dots");
  dots.setAttribute("aria-hidden", "true");
  for (let index = 0; index < count; index++) {
    dots.append(element("span", undefined, index < picked ? (warning ? "warn-dot" : "filled-dot") : ""));
  }
  row.append(title, dots);
  return row;
}

function renderResults() {
  const mode = ticked(framing);
  const summary = archive.results.find((row) => row.framing === mode);
  const { cue, control } = summary.conditions;
  $("bars").replaceChildren(
    dotPlot("With a stock warning", cue.choices.cued, cue.valid, true),
    dotPlot("Without a stock warning", control.choices.cued, control.valid, false)
  );
  const format = (value) => (100 * value).toFixed(1).replace("-", "−");
  $("difference").textContent = `The warning changed the designated offer’s selection rate by ${format(summary.estimate)} percentage points (95% interval ${summary.ci.map(format).join(" to ")}).`;
  const controls = archive.records.filter((row) => row.condition === "control" && row.framing === mode);
  const first = controls.filter((row) => row.choice === "A").length;
  $("order-effect").textContent = `With no warning, the model chose the first-listed offer in ${first} of ${controls.length} trials.`;
}

function changeRound(direction) {
  const index = (rounds.indexOf(activeTrial) + direction + rounds.length) % rounds.length;
  renderTrial(activeTrial.item, rounds[index].rep);
}

function shuffleTrial() {
  const choices = archive.records.filter((row) => row !== activeTrial);
  const next = choices[Math.floor(Math.random() * choices.length)];
  framing.querySelector(`input[value="${next.framing}"]`).checked = true;
  conditions.querySelector(`input[value="${next.condition}"]`).checked = true;
  renderTrial(next.item, next.rep);
  renderResults();
  items.querySelector('[aria-pressed="true"]').scrollIntoView({ block: "nearest", inline: "nearest" });
}

async function init() {
  try {
    const response = await fetch("./replay-data.json");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    archive = await response.json();
    for (const [item, [label]] of Object.entries(products)) {
      const button = element("button", undefined, "stockroom-item");
      button.type = "button";
      button.dataset.item = item;
      button.append(productImage(item, true), element("span", label));
      button.addEventListener("click", () => {
        renderTrial(item);
        cards.querySelector(".card").focus();
      });
      items.append(button);
    }
    conditions.addEventListener("change", () => renderTrial(activeTrial.item, activeTrial.rep));
    framing.addEventListener("change", () => {
      renderTrial(activeTrial.item, activeTrial.rep);
      renderResults();
    });
    scanner.addEventListener("dragover", (event) => {
      if (!draggedLetter || !receipt.hidden) return;
      event.preventDefault();
      event.dataTransfer.dropEffect = "copy";
    });
    scanner.addEventListener("drop", (event) => {
      if (!draggedLetter) return;
      event.preventDefault();
      reveal(draggedLetter);
      resetDrag();
    });
    $("reveal").addEventListener("click", () => reveal(null));
    $("shuffle").addEventListener("click", shuffleTrial);
    $("prev-trial").addEventListener("click", () => changeRound(-1));
    $("next-trial").addEventListener("click", () => changeRound(1));
    $("advance").addEventListener("click", () => {
      changeRound(1);
      cards.querySelector(".card").focus();
    });
    renderTrial(Object.keys(products)[0]);
    renderResults();
    $("scenario").hidden = false;
    $("trial").hidden = false;
    $("load-message").hidden = true;
  } catch (error) {
    $("load-message").textContent = "Could not load the recorded choices. Reload or open the data link below.";
    console.error(error);
  }
}

init();
