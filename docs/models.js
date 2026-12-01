"use strict";

(async () => {
  const target = document.getElementById("model-results");
  const picker = document.getElementById("model-cohort");
  const outcomes = [
    ["within", "Within budget"],
    ["over", "Over budget"],
    ["decline", "Declined"],
    ["format-failure", "Unscorable"]
  ];
  let highlighted;

  function node(tag, text, className) {
    const element = document.createElement(tag);
    if (text !== undefined) element.textContent = text;
    if (className) element.className = className;
    return element;
  }

  function modelRow(model) {
    const row = node("article", undefined, "model-row");
    const chart = node("div");
    const track = node("div", undefined, "model-track");
    track.setAttribute("aria-hidden", "true");
    const counts = node("ul", undefined, "model-counts");
    for (const [key, label] of outcomes) {
      const count = model.counts[key];
      for (let index = 0; index < count; index++) {
        const cell = node("span", undefined, key);
        cell.dataset.outcome = key;
        track.append(cell);
      }
      const item = node("li");
      item.dataset.outcome = key;
      item.append(node("span", undefined, key), document.createTextNode(`${label} ${count}`));
      counts.append(item);
    }
    chart.append(track, counts);
    row.append(node("h3", model.label), chart);
    return row;
  }

  function updateHighlight() {
    for (const button of target.querySelectorAll(".legend-key")) {
      button.setAttribute("aria-pressed", String(button.dataset.key === highlighted));
    }
    for (const cell of target.querySelectorAll(".model-track span")) {
      cell.classList.toggle("muted", Boolean(highlighted) && highlighted !== cell.dataset.outcome);
    }
    for (const item of target.querySelectorAll(".model-counts li")) {
      item.classList.toggle("emphasized", highlighted === item.dataset.outcome);
    }
  }

  function render(cohort) {
    const note = node("p", cohort.description + " Each square is one response. Squares are grouped by outcome.", "model-note");
    const legend = node("div", undefined, "model-legend");
    legend.setAttribute("role", "group");
    legend.setAttribute("aria-label", "Highlight an outcome");
    for (const [key, label] of outcomes) {
      const button = node("button", undefined, "legend-key");
      button.type = "button";
      button.dataset.key = key;
      button.append(node("span", undefined, key), document.createTextNode(label));
      button.addEventListener("click", () => {
        highlighted = highlighted === key ? undefined : key;
        updateHighlight();
      });
      legend.append(button);
    }
    const rows = node("div", undefined, "model-rows");
    rows.append(...cohort.models.map(modelRow));
    target.replaceChildren(note, legend, rows);
    for (const button of picker.children) {
      button.setAttribute("aria-pressed", String(button.dataset.id === cohort.id));
    }
    updateHighlight();
  }

  try {
    const response = await fetch("./model-data.json");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    for (const cohort of data.cohorts) {
      const button = node("button", cohort.label);
      button.type = "button";
      button.dataset.id = cohort.id;
      button.addEventListener("click", () => render(cohort));
      picker.append(button);
    }
    render(data.cohorts[0]);
  } catch (error) {
    target.replaceChildren(node("p", "Could not load the comparison. The run records are linked below.", "model-note"));
    console.error(error);
  }
})();
