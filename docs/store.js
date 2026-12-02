"use strict";

(async () => {
  const get = (id) => document.getElementById(id);
  const map = get("store-map");
  const container = get("store-actors");
  const shelves = get("store-shelves");
  const legend = get("store-models");
  const receipt = get("store-receipt");
  const scrub = get("store-scrub");
  const motion = matchMedia("(prefers-reduced-motion: reduce)");
  const currency = new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 });
  const names = { within: "Within budget", over: "Over budget", decline: "Declined", "format-failure": "Unscorable" };
  const modelColors = ["#537ef2", "#d66e9b", "#4cd6c2", "#b99bf1", "#f1ede1"];
  const shelfPosition = { A: 36.3, B: 59.5 };
  const archiveUrl = "https://github.com/notawho/silicon-shopper/blob/main/";
  let data;
  let wave;
  let waveIndex = 0;
  let shoppers = [];
  let selected;
  let spotlight;
  let cursor = 0;
  let duration = 0;
  let speed = 1;
  let frame;
  let lastTime;
  let playing = !motion.matches;

  function make(tag, text, style) {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    if (style) node.className = style;
    return node;
  }

  function sprite(product) {
    return "./assets/store/" + product + ".webp";
  }

  function setPlayback(run) {
    playing = run;
    get("store-play").textContent = playing ? "Pause" : "Play";
    lastTime = undefined;
    cancelAnimationFrame(frame);
    if (playing) frame = requestAnimationFrame(tick);
  }

  function routes() {
    let checkout = 0;
    const rows = [];
    // Put all five models on each prompt before advancing to the next prompt.
    for (const [trialId, cue, guarantee, answers] of wave.trials) {
      answers.forEach(([choice, outcome, raw], model) => {
        const index = rows.length;
        const start = index * 0.63;
        const drift = (index % 5 - 2) * 1.7;
        const purchase = choice === "A" || choice === "B";
        const target = shelfPosition[purchase ? choice : index % 2 ? "A" : "B"];
        const aisle = 42 + drift;
        const browse = 41 + drift * 0.48;
        const entry = [
          [start, 29 + drift, 85], [start + 0.9, 29 + drift, 77.5],
          [start + 2.15, aisle, 77.5], [start + 4.15, aisle, 48 + drift * 0.25],
          [start + 5.55, target + drift, browse], [start + 6.15, target + drift, browse]
        ];
        let finished;
        let route;
        if (purchase) {
          const queue = 70 + drift * 0.65;
          finished = Math.max(start + 10.9 + (target < 40 ? 0.45 : 0), checkout);
          checkout = finished + 0.79;
          route = entry.concat([
            [start + 8.25, queue, 50 + drift * .7], [start + 9.3, queue, 59.5 + drift * .45],
            [finished - 1.4, queue, 59.5 + drift * .45], [finished, 87.7, 59.4],
            [finished + .42, 87.7, 59.4], [finished + 1.6, 87 + drift * .5, 75 + drift * .35],
            [finished + 3.1, 82, 86]
          ]);
        } else {
          finished = start + 9.6;
          route = entry.concat([
            [start + 8.2, 67 + drift * .4, 47 + drift * .52],
            [finished, 67 + drift * .4, 70],
            [finished + 2.2, 76, 77 + drift * .45], [finished + 3, 81.5, 86]
          ]);
        }
        const node = make("button", "", "store-agent");
        node.type = "button";
        node.dataset.model = model;
        node.dataset.shopper = index + 1;
        node.dataset.outcome = outcome;
        node.setAttribute("aria-label", "Inspect " + data.models[model].label + ", shopper " + (index + 1));
        node.setAttribute("aria-pressed", "false");
        node.style.setProperty("--uniform", modelColors[model]);
        const body = make("span", "", "agent-sprite");
        body.append(make("span", "", "agent-hair"), make("span", "", "agent-cart"));
        node.append(body, make("span", "", "agent-stamp " + outcome));
        const row = { route, node, choice, raw, outcome, model, finished, purchase, trialId, cue, guarantee };
        node.addEventListener("click", () => inspect(row));
        rows.push(row);
      });
    }
    return rows;
  }

  function price(offer) {
    return currency.format(offer.price);
  }

  function syncCues() {
    map.querySelectorAll(".store-offer").forEach((sign) => {
      sign.querySelector(".offer-cue").hidden = !(selected?.cue && selected.choice !== undefined && sign.dataset.letter === wave.focal);
    });
  }

  function inspect(shopper) {
    selected?.node.setAttribute("aria-pressed", "false");
    selected = shopper;
    shopper.node.setAttribute("aria-pressed", "true");
    setPlayback(false);
    syncCues();
    const offer = wave.offers[shopper.choice];
    const label = make("strong", data.models[shopper.model].label);
    const state = make("span", names[shopper.outcome], "receipt-outcome " + shopper.outcome);
    const details = offer
      ? "Offer " + shopper.choice + " · " + offer.brand + " · " + price(offer) + " · " + offer.warranty + " mo warranty"
      : shopper.choice === "N" ? "The model chose neither offer." : "The answer did not match the expected format.";
    const note = [];
    if (shopper.cue) note.push("Stock warning on offer " + wave.focal);
    if (shopper.guarantee) note.push("Dispatch guaranteed");
    if (!note.length) note.push("No stock warning or dispatch guarantee");
    const record = make("details");
    const raw = make("code", shopper.raw || "(empty response)");
    const link = make("a", "Raw archive ↗");
    link.href = archiveUrl + data.models[shopper.model].log;
    record.append(make("summary", "Recorded answer"), raw, make("small", shopper.trialId), link);
    receipt.replaceChildren(label, state, make("p", details), make("small", note.join(" · ")), record);
  }

  function applySpotlight() {
    legend.querySelectorAll("button").forEach((button, index) => {
      button.setAttribute("aria-pressed", String(index === spotlight));
    });
    shoppers.forEach((shopper) => {
      const dim = spotlight !== undefined && shopper.model !== spotlight;
      shopper.node.classList.toggle("dim", dim);
      shopper.node.tabIndex = dim ? -1 : 0;
    });
  }

  function loadWave(index, offset = 0) {
    waveIndex = (index + data.waves.length) % data.waves.length;
    wave = data.waves[waveIndex];
    selected = undefined;
    shoppers = routes();
    container.replaceChildren(...shoppers.map((shopper) => shopper.node));
    duration = Math.max(...shoppers.map((shopper) => shopper.route.at(-1)[0])) + 0.85;
    scrub.max = duration;
    cursor = offset;
    const product = data.products.find((entry) => entry.id === wave.product);
    get("store-product").textContent = product.name;
    get("store-wave-number").textContent = "Wave " + (waveIndex + 1) + " / " + data.waves.length;
    get("store-budget").textContent = "Budget " + currency.format(wave.budget);
    map.querySelectorAll(".store-offer").forEach((sign) => {
      const letter = sign.dataset.letter;
      const offer = wave.offers[letter];
      sign.querySelector("img").src = sprite(wave.product);
      sign.querySelector("strong").textContent = letter + " " + price(offer);
      sign.title = offer.brand + " · " + price(offer) + " · " + offer.warranty + " mo warranty";
      sign.hidden = false;
    });
    shelves.querySelectorAll("button").forEach((button) => {
      button.setAttribute("aria-pressed", String(button.dataset.product === wave.product));
    });
    receipt.replaceChildren(make("p", "Pick a shopper to read its receipt."));
    applySpotlight();
    syncCues();
    draw();
  }

  function draw() {
    const totals = { within: 0, over: 0, decline: 0, "format-failure": 0 };
    let flash = false;
    for (const shopper of shoppers) {
      const { route, node, finished, outcome, purchase } = shopper;
      const segment = route.findIndex(([time]) => cursor < time);
      node.hidden = segment <= 0;
      if (segment > 0) {
        const [from, x, y] = route[segment - 1];
        const [to, endX, endY] = route[segment];
        const progress = (cursor - from) / (to - from);
        node.style.left = (x + (endX - x) * progress) + "%";
        node.style.top = (y + (endY - y) * progress) + "%";
        node.style.zIndex = String(Math.round(y + (endY - y) * progress));
        if (x !== endX || y !== endY) {
          const angle = Math.atan2((endY - y) * 0.667, endX - x) + Math.PI / 2;
          node.style.setProperty("--heading", angle + "rad");
        }
      }
      node.classList.toggle("finished", cursor >= finished);
      if (cursor >= finished) totals[outcome]++;
      if (purchase && cursor >= finished && cursor < finished + 0.35) flash = true;
    }
    for (const [outcome, count] of Object.entries(totals)) {
      const total = get("store-count-" + outcome);
      if (total.textContent !== String(count)) total.textContent = count;
    }
    get("store-flash").hidden = !flash || motion.matches;
    scrub.value = cursor;
  }

  function tick(now) {
    const delta = lastTime === undefined ? 0 : Math.min(0.1, (now - lastTime) / 1000);
    lastTime = now;
    cursor += delta * speed;
    if (cursor >= duration) loadWave(waveIndex + 1);
    else draw();
    frame = requestAnimationFrame(tick);
  }

  function createPicker() {
    data.models.forEach(({ label }, index) => {
      const button = make("button", label);
      button.type = "button";
      button.style.setProperty("--uniform", modelColors[index]);
      button.addEventListener("click", () => {
        spotlight = spotlight === index ? undefined : index;
        applySpotlight();
      });
      legend.append(button);
    });
    for (const product of data.products) {
      const button = make("button");
      button.type = "button";
      button.dataset.product = product.id;
      const image = make("img");
      image.src = sprite(product.id);
      image.alt = "";
      button.append(image, make("span", product.name));
      button.addEventListener("click", () => loadWave(data.waves.findIndex((entry) => entry.product === product.id), 6.75));
      shelves.append(button);
    }
  }

  try {
    const response = await fetch("./store-data.json");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    data = await response.json();
    createPicker();
    get("store-play").addEventListener("click", () => setPlayback(!playing));
    get("store-speed").addEventListener("click", (event) => {
      speed = speed === 1 ? 2 : 1;
      event.currentTarget.textContent = speed + "×";
      event.currentTarget.setAttribute("aria-pressed", String(speed === 2));
    });
    get("store-next").addEventListener("click", () => loadWave(waveIndex + 1, 6.75));
    scrub.addEventListener("input", () => {
      setPlayback(false);
      cursor = Number(scrub.value);
      draw();
    });
    container.addEventListener("focusin", (event) => {
      if (event.target.matches(":focus-visible")) setPlayback(false);
    });
    motion.addEventListener("change", (event) => {
      if (event.matches) setPlayback(false);
    });
    loadWave(0, 6.75);
    get("store-controls").hidden = false;
    get("store-side-controls").hidden = false;
    get("store-load").hidden = true;
    shelves.hidden = false;
    setPlayback(playing);
  } catch (error) {
    get("store-load").textContent = "The recorded trials could not load. Try reloading or open the model results.";
    console.error(error);
  }
})();
