const VitrinaState = {
  entries: [],
  query: "",
  appearance: "all",
};

const VitrinaLabels = { light: "Light", dark: "Dark" };

async function loadVitrina() {
  const response = await fetch("vitrina-manifest.json", { cache: "no-store" });
  const manifest = await response.json();
  VitrinaState.entries = manifest.entries;
  const date = new Date(manifest.generatedAt).toLocaleString("es-MX", { dateStyle: "medium", timeStyle: "short" });
  document.getElementById("vitrina-meta").textContent =
    `${manifest.entries.length} componentes · ${manifest.device} · ${date}`;
  bindVitrinaControls();
  renderVitrina();
  focusVitrinaHash();
}

function focusVitrinaHash() {
  const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
  if (!target) return;
  target.scrollIntoView({ block: "center" });
  target.classList.add("is-focused");
}

function bindVitrinaControls() {
  document.getElementById("vitrina-search").addEventListener("input", (event) => {
    VitrinaState.query = event.target.value.trim().toLowerCase();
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
}

function filteredVitrinaEntries() {
  return VitrinaState.entries.filter((entry) => matchesVitrinaQuery(entry) && visibleVitrinaSnapshots(entry).length > 0);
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
  return [...groups.entries()].sort(([a], [b]) => a.localeCompare(b, "es"));
}

function renderVitrina() {
  const groups = groupVitrinaEntries(filteredVitrinaEntries());
  renderVitrinaCategories(groups);
  renderVitrinaCatalog(groups);
}

function renderVitrinaCategories(groups) {
  const navigation = document.getElementById("vitrina-categories");
  navigation.replaceChildren(
    ...groups.map(([category, entries]) => {
      const link = element("a", { href: `#${vitrinaAnchor(category)}` }, category);
      link.append(element("span", {}, String(entries.length)));
      return link;
    })
  );
}

function renderVitrinaCatalog(groups) {
  const catalog = document.getElementById("vitrina-catalog");
  if (groups.length === 0) {
    catalog.replaceChildren(element("p", { class: "vitrina-empty" }, "Sin resultados."));
    return;
  }
  catalog.replaceChildren(
    ...groups.map(([category, entries]) => {
      const section = element("section", { class: "vitrina-section", id: vitrinaAnchor(category) });
      const grid = element("div", { class: "vitrina-grid" });
      grid.append(...entries.map(vitrinaCard));
      section.append(element("h2", {}, category), grid);
      return section;
    })
  );
}

function vitrinaCard(entry) {
  const card = element("article", { class: "vitrina-card", id: entry.id });
  const stages = element("div", { class: "vitrina-stages" });
  stages.append(...visibleVitrinaSnapshots(entry).map((snapshot) => vitrinaStage(entry, snapshot)));

  const info = element("div", { class: "vitrina-info" });
  const title = element("div", { class: "vitrina-title" });
  title.append(element("h3", {}, entry.name), element("a", { class: "vitrina-link", href: `#${entry.id}`, title: "Enlace a este componente" }, "#"));
  info.append(title, vitrinaSource(entry));
  if (entry.tags.length > 0) {
    const tags = element("div", { class: "vitrina-tags" });
    tags.append(...entry.tags.map((tag) => element("span", { class: "vitrina-tag" }, tag)));
    info.append(tags);
  }
  card.append(stages, info);
  return card;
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

function vitrinaStage(entry, snapshot) {
  const stage = element("div", { class: `vitrina-stage is-${snapshot.appearance}` });
  const image = element("img", {
    src: snapshot.image,
    alt: `${entry.name} · ${VitrinaLabels[snapshot.appearance]}`,
    width: Math.round(snapshot.width),
    loading: "lazy",
  });
  stage.append(image, element("span", { class: "vitrina-stage-label" }, VitrinaLabels[snapshot.appearance]));
  stage.addEventListener("click", () => openVitrinaViewer(image.src, image.alt));
  return stage;
}

function openVitrinaViewer(source, caption) {
  document.getElementById("vitrina-viewer-image").src = source;
  document.getElementById("vitrina-viewer-caption").textContent = caption;
  document.getElementById("vitrina-viewer").showModal();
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
    element("p", { class: "vitrina-empty" }, "No se encontró vitrina-manifest.json. Ejecuta: vitrina.py run")
  );
});
