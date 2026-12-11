const VitrinaState = {
  entries: [],
  query: "",
  appearance: "all",
  showUnclassified: true,
  category: null,
  selected: null,
};

const VitrinaUnclassified = "Sin clasificar";
const VitrinaLabels = { light: "Light", dark: "Dark" };
const VitrinaCanvasLabels = { light: "Día", dark: "Noche" };

async function loadVitrina() {
  const response = await fetch("vitrina-manifest.json", { cache: "no-store" });
  const manifest = await response.json();
  VitrinaState.entries = manifest.entries;
  const date = new Date(manifest.generatedAt).toLocaleString("es-MX", { dateStyle: "medium", timeStyle: "short" });
  document.getElementById("vitrina-meta").textContent =
    `${manifest.entries.length} componentes · ${manifest.device} · ${date}`;
  bindVitrinaControls();
  applyVitrinaRoute();
}

function bindVitrinaControls() {
  document.getElementById("vitrina-search").addEventListener("input", (event) => {
    VitrinaState.query = event.target.value.trim().toLowerCase();
    if (VitrinaState.selected) {
      location.hash = "";
      return;
    }
    renderVitrina();
  });
  document.querySelectorAll("[data-appearance]").forEach((button) => {
    button.addEventListener("click", () => {
      VitrinaState.appearance = button.dataset.appearance;
      document.querySelectorAll("[data-appearance]").forEach((other) => {
        other.setAttribute("aria-pressed", String(other === button));
      });
      renderVitrina();
    });
  });
  const unclassified = document.getElementById("vitrina-unclassified");
  document.getElementById("vitrina-unclassified-toggle").hidden =
    !VitrinaState.entries.some((entry) => entry.category === VitrinaUnclassified);
  unclassified.addEventListener("change", () => {
    VitrinaState.showUnclassified = unclassified.checked;
    const current = VitrinaState.selected ? VitrinaState.selected.category : VitrinaState.category;
    if (!VitrinaState.showUnclassified && current === VitrinaUnclassified) {
      location.hash = "";
      return;
    }
    renderVitrina();
  });
  window.addEventListener("hashchange", applyVitrinaRoute);
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && VitrinaState.selected) {
      location.hash = vitrinaAnchor(VitrinaState.selected.category);
    }
  });
}

function applyVitrinaRoute() {
  const route = decodeURIComponent(location.hash.slice(1));
  const entry = VitrinaState.entries.find((candidate) => candidate.id === route);
  VitrinaState.selected = entry || null;
  VitrinaState.category = entry ? entry.category : vitrinaCategoryFor(route);
  renderVitrina();
  window.scrollTo(0, 0);
  animateVitrinaCatalog();
}

function animateVitrinaCatalog() {
  const catalog = document.getElementById("vitrina-catalog");
  catalog.classList.remove("is-entering");
  void catalog.offsetWidth;
  catalog.classList.add("is-entering");
}

function vitrinaCategoryFor(anchor) {
  const entry = VitrinaState.entries.find((candidate) => vitrinaAnchor(candidate.category) === anchor);
  return entry ? entry.category : null;
}

function filteredVitrinaEntries() {
  return VitrinaState.entries.filter((entry) =>
    (VitrinaState.showUnclassified || entry.category !== VitrinaUnclassified) &&
    matchesVitrinaQuery(entry) &&
    visibleVitrinaSnapshots(entry).length > 0
  );
}

function matchesVitrinaQuery(entry) {
  const query = VitrinaState.query;
  if (!query) return true;
  return [entry.name, entry.category, entry.file, ...entry.tags].some((value) => value.toLowerCase().includes(query));
}

function visibleVitrinaSnapshots(entry) {
  const appearance = VitrinaState.appearance;
  return entry.snapshots.filter((snapshot) => appearance === "all" || snapshot.appearance === appearance);
}

function groupVitrinaEntries(entries) {
  const groups = new Map();
  entries.forEach((entry) => {
    if (!groups.has(entry.category)) groups.set(entry.category, []);
    groups.get(entry.category).push(entry);
  });
  return [...groups.entries()].sort(([a], [b]) =>
    (a === VitrinaUnclassified) - (b === VitrinaUnclassified) || a.localeCompare(b, "es")
  );
}

function renderVitrina() {
  const entries = filteredVitrinaEntries();
  const groups = groupVitrinaEntries(entries);
  renderVitrinaCategories(groups, entries.length);
  if (VitrinaState.selected) {
    renderVitrinaDetail(VitrinaState.selected);
    return;
  }
  renderVitrinaCatalog(groups.filter(([category]) => !VitrinaState.category || category === VitrinaState.category));
}

function renderVitrinaCategories(groups, total) {
  document.getElementById("vitrina-categories").replaceChildren(
    vitrinaCategoryLink("Todos", "#", total, VitrinaState.category === null),
    ...groups.map(([category, entries]) =>
      vitrinaCategoryLink(category, `#${vitrinaAnchor(category)}`, entries.length, VitrinaState.category === category)
    )
  );
}

function vitrinaCategoryLink(label, href, count, current) {
  const link = element("a", { href }, label);
  if (current) link.setAttribute("aria-current", "page");
  link.append(element("span", {}, String(count)));
  return link;
}

function renderVitrinaCatalog(groups) {
  const catalog = document.getElementById("vitrina-catalog");
  if (groups.length === 0) {
    catalog.replaceChildren(element("p", { class: "vitrina-empty" }, "Sin resultados."));
    return;
  }
  catalog.replaceChildren(
    ...groups.map(([category, entries]) => {
      const section = element("section", { class: "vitrina-section" });
      const grid = element("div", { class: "vitrina-grid" });
      grid.append(...entries.map(vitrinaCard));
      section.append(element("h2", {}, category), grid);
      return section;
    })
  );
}

function vitrinaCard(entry) {
  const card = element("article", { class: "vitrina-card" });
  const stages = element("a", { class: "vitrina-stages", href: `#${entry.id}`, title: "Abrir en el lienzo" });
  stages.append(...visibleVitrinaSnapshots(entry).map((snapshot) => vitrinaStage(entry, snapshot)));

  const info = element("div", { class: "vitrina-info" });
  info.append(element("h3", {}, entry.name), vitrinaSource(entry));
  if (entry.tags.length > 0) info.append(vitrinaTags(entry));
  card.append(stages, info);
  return card;
}

function vitrinaStage(entry, snapshot) {
  const stage = element("div", { class: `vitrina-stage is-${snapshot.appearance}` });
  stage.append(
    element("img", {
      src: snapshot.image,
      alt: `${entry.name} · ${VitrinaLabels[snapshot.appearance]}`,
      width: Math.round(snapshot.width),
      loading: "lazy",
    }),
    element("span", { class: "vitrina-stage-label" }, VitrinaLabels[snapshot.appearance])
  );
  return stage;
}

function renderVitrinaDetail(entry) {
  const heading = element("div", { class: "vitrina-detail-heading" });
  heading.append(element("h2", {}, entry.name), vitrinaSource(entry));
  if (entry.tags.length > 0) heading.append(vitrinaTags(entry));

  const canvas = element("div", { class: "vitrina-canvas" });
  canvas.append(...entry.snapshots.map((snapshot) => vitrinaArtboard(entry, snapshot)));

  const detail = element("section", { class: "vitrina-detail" });
  detail.append(
    element("a", { class: "vitrina-back", href: `#${vitrinaAnchor(entry.category)}` }, `← ${entry.category}`),
    heading,
    canvas
  );
  document.getElementById("vitrina-catalog").replaceChildren(detail);
}

function vitrinaArtboard(entry, snapshot) {
  const label = VitrinaCanvasLabels[snapshot.appearance];
  const width = Math.round(snapshot.width);
  const ratio = snapshot.width / snapshot.height;
  const artboard = element("figure", { class: `vitrina-artboard is-${snapshot.appearance}` });
  artboard.append(
    element("figcaption", {}, label),
    element("img", {
      src: snapshot.image,
      alt: `${entry.name} · ${label}`,
      style: `width: min(${width}px, 100%, calc((100vh - 340px) * ${ratio.toFixed(4)}))`,
    })
  );
  return artboard;
}

function vitrinaTags(entry) {
  const tags = element("div", { class: "vitrina-tags" });
  tags.append(...entry.tags.map((tag) => element("span", { class: "vitrina-tag" }, tag)));
  return tags;
}

function vitrinaSource(entry) {
  const reference = `${entry.file}:${entry.line}`;
  const button = element("button", { class: "vitrina-source", type: "button", title: "Copiar ubicación" }, reference);
  button.addEventListener("click", async () => {
    await navigator.clipboard.writeText(reference);
    button.textContent = "Copiado";
    setTimeout(() => { button.textContent = reference; }, 1200);
  });
  return button;
}

function vitrinaAnchor(category) {
  return `categoria-${category.toLowerCase().normalize("NFD").replace(/[^a-z0-9]+/g, "-")}`;
}

function element(tag, attributes = {}, text) {
  const node = document.createElement(tag);
  Object.entries(attributes).forEach(([name, value]) => node.setAttribute(name, value));
  if (text !== undefined) node.textContent = text;
  return node;
}

loadVitrina().catch(() => {
  document.getElementById("vitrina-catalog").replaceChildren(
    element("p", { class: "vitrina-empty" }, "No se encontró vitrina-manifest.json. Ejecuta: ./vitrina run")
  );
});
