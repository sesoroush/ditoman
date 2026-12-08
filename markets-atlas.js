(() => {
  "use strict";

  const form = document.querySelector(".ma-filters");
  if (!form) return;

  const fa = document.documentElement.lang === "fa";
  const list = document.getElementById("ma-list");
  const map = document.getElementById("ma-map");
  const svg = document.getElementById("ma-map-svg");
  const pins = document.getElementById("ma-pins");
  const picked = document.getElementById("ma-map-picked");
  const viewButtons = [...document.querySelectorAll(".ma-view button")];
  const count = document.getElementById("ma-count");
  const noResults = document.getElementById("ma-empty");
  const edition = document.querySelector(".ma-edition");
  const reset = form.querySelector(".ma-reset");
  const fields = [...form.querySelectorAll("input[name], select[name]")];
  const number = new Intl.NumberFormat(fa ? "fa" : "en");
  const svgNS = "http://www.w3.org/2000/svg";
  const stopWords = new Set(["در", "و", "in", "at", "and", "the"]);
  let matching = [];
  let zoomFactor = 1;

  function normalize(value) {
    return value.normalize("NFKC").toLowerCase()
      .replace(/[يى]/g, "ی").replace(/ك/g, "ک")
      .replace(/[\u064b-\u065f]/g, "")
      .replace(/[^\p{L}\p{M}\p{N}]+/gu, " ").trim();
  }

  const records = [...list.children].map(card => {
    const link = card.querySelector("h2 a");
    return { card, link, terms: normalize(card.dataset.search), ...card.dataset };
  });

  function matches(record, state) {
    const { q, country, area, kind, sector, intent, trade, price, tax, bargain } = state;
    const tokens = normalize(q).split(" ").filter(word => word && !stopWords.has(word));
    const tradeMatch = trade === "wholesale" ? ["B2B", "B2B_B2C"].includes(record.trade)
      : trade === "retail" ? ["B2C", "B2B_B2C"].includes(record.trade)
      : !trade || trade === record.trade;
    const areaMatch = !area || [`city:${record.city}`, `province_or_state:${record.province}`].includes(area);
    const reported = (filter, value) => !filter || (filter === "Unknown" ? value !== "N/A" : filter === value);
    return tokens.every(word => record.terms.includes(word))
      && (!country || country === record.country) && areaMatch && (!kind || kind === record.kind)
      && (!sector || record.sector.split(" ").includes(sector))
      && (!intent || record.intent.split(" ").includes(intent))
      && tradeMatch && (!price || price === record.price)
      && reported(tax, record.tax) && reported(bargain, record.bargain);
  }

  function showPlaces(group) {
    const links = document.createElement("ul");
    for (const record of group) {
      const row = document.createElement("li");
      row.append(record.link.cloneNode(true));
      links.append(row);
    }
    picked.replaceChildren(links);
  }

  function coordinates(record) {
    return [(Number(record.lng) + 180) * 2, (90 - Number(record.lat)) * 2];
  }

  function fitMap() {
    const points = matching.map(coordinates);
    let centerX = 360;
    let centerY = 180;
    let width = 720;
    if (points.length && points.length < records.length) {
      const xs = points.map(([x]) => x);
      const ys = points.map(([, y]) => y);
      const west = Math.min(...xs);
      const east = Math.max(...xs);
      const north = Math.min(...ys);
      const south = Math.max(...ys);
      centerX = (west + east) / 2;
      centerY = (north + south) / 2;
      width = Math.min(720, Math.max(12, (east - west) * 1.3, (south - north) * 2.6));
    }
    width = Math.min(720, width * zoomFactor);
    const height = width / 2;
    const x = Math.max(0, Math.min(720 - width, centerX - width / 2));
    const y = Math.max(0, Math.min(360 - height, centerY - height / 2));
    svg.setAttribute("viewBox", [x, y, width, height].join(" "));
    return { x, y, width, height };
  }

  function renderMap() {
    const { x, y, width, height } = fitMap();
    picked.replaceChildren();
    pins.replaceChildren();
    const groups = new Map();
    const markerRadius = width * 0.013;
    for (const record of matching) {
      const [px, py] = coordinates(record);
      if (px < x || px > x + width || py < y || py > y + height) continue;
      const key = [px, py].map(pos => Math.floor(pos / (markerRadius * 2.6))).join(",");
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(record);
    }
    for (const group of groups.values()) {
      const [px, py] = coordinates(group[0]);
      const marker = document.createElementNS(svgNS, "a");
      const label = group.length === 1 ? group[0].link.textContent : `${number.format(group.length)} ${fa ? "بازار" : "markets"}`;
      marker.setAttribute("href", group.length === 1 ? group[0].link.getAttribute("href") : "#ma-map-picked");
      marker.setAttribute("aria-label", label);
      const title = document.createElementNS(svgNS, "title");
      title.textContent = label;
      const dot = document.createElementNS(svgNS, "circle");
      dot.setAttribute("cx", px);
      dot.setAttribute("cy", py);
      dot.setAttribute("r", markerRadius);
      marker.append(title, dot);
      if (group.length > 1) {
        const label = document.createElementNS(svgNS, "text");
        label.setAttribute("x", px);
        label.setAttribute("y", py);
        label.setAttribute("font-size", markerRadius);
        label.setAttribute("aria-hidden", "true");
        label.textContent = number.format(group.length);
        marker.append(label);
        marker.addEventListener("click", event => {
          event.preventDefault();
          showPlaces(group);
        });
      }
      pins.append(marker);
    }
  }

  // The site-wide search dialog owns ?q=. Keep atlas search links independent.
  const urlKey = name => name === "q" ? "query" : name;

  function restore() {
    const params = new URLSearchParams(location.search);
    for (const field of fields) {
      const value = params.get(urlKey(field.name)) || "";
      field.value = field.name === "q" ? value.slice(0, 160) : value;
    }
  }

  function render(view, updateURL) {
    const state = Object.fromEntries(fields.map(field => [field.name, field.value.trim()]));
    matching = records.filter(record => matches(record, state));
    reset.hidden = !Object.values(state).some(Boolean);
    const visible = new Set(matching);
    for (const record of records) record.card.hidden = !visible.has(record);
    const mapView = view === "map";
    list.hidden = mapView;
    map.hidden = !mapView || !matching.length;
    noResults.hidden = matching.length > 0;
    count.textContent = `${number.format(matching.length)} ${fa ? "بازار" : matching.length === 1 ? "market" : "markets"}`;
    for (const button of viewButtons) button.setAttribute("aria-pressed", String(button.dataset.view === view));
    if (mapView) renderMap();
    const current = new URL(location.href);
    if (updateURL) {
      for (const [field, value] of Object.entries(state)) {
        if (value) current.searchParams.set(urlKey(field), value);
        else current.searchParams.delete(urlKey(field));
      }
      if (mapView) current.searchParams.set("view", "map");
      else current.searchParams.delete("view");
      history.replaceState(null, "", current);
    }
    const sibling = new URL(edition.href);
    sibling.search = current.search;
    sibling.hash = current.hash;
    edition.href = sibling;
  }

  const view = () => new URLSearchParams(location.search).get("view") === "map" ? "map" : "list";
  function applyFilters() {
    zoomFactor = 1;
    render(view(), true);
  }
  form.addEventListener("input", applyFilters);
  form.addEventListener("submit", event => {
    event.preventDefault();
    applyFilters();
  });
  form.addEventListener("reset", () => requestAnimationFrame(applyFilters));
  for (const button of viewButtons) {
    button.addEventListener("click", () => render(button.dataset.view, true));
  }
  for (const button of map.querySelectorAll("[data-zoom]")) {
    button.addEventListener("click", () => {
      zoomFactor = Math.max(0.25, Math.min(8, zoomFactor * (button.dataset.zoom === "in" ? 0.67 : 1.5)));
      renderMap();
    });
  }
  window.addEventListener("popstate", () => {
    restore();
    zoomFactor = 1;
    render(view(), false);
  });
  restore();
  render(view(), false);
  form.hidden = false;
  document.querySelector(".ma-view").hidden = false;
})();
