function initFelietony() {
  const catalog = document.querySelector(".e8-felietony");
  const filters = catalog?.querySelector(".e8-felietony-filters");
  if (!filters) return;

  const fields = [...filters.querySelectorAll("input, select")];
  const cards = [...catalog.querySelectorAll(".e8-felietony-card")];
  const empty = catalog.querySelector(".e8-felietony-empty");
  const params = new URLSearchParams(window.location.search);
  const normalize = value => value.toLocaleLowerCase("pl-PL")
    .normalize("NFD").replace(/\p{M}/gu, "").replace(/ł/g, "l");
  const entries = cards.map(card => ({
    card,
    text: normalize(card.innerText),
    lektura: [...card.querySelectorAll("[data-lektura]")].map(tag => tag.dataset.lektura),
    temat: [...card.querySelectorAll("[data-temat]")].map(tag => tag.dataset.temat),
  }));

  function applyFilters() {
    const values = Object.fromEntries(fields.map(field => [field.name, field.value]));
    const words = normalize(values.q.trim()).split(/\s+/).filter(Boolean);
    for (const entry of entries) {
      entry.card.hidden = !words.every(word => entry.text.includes(word))
        || (values.lektura && !entry.lektura.includes(values.lektura))
        || (values.temat && !entry.temat.includes(values.temat));
    }
    empty.hidden = entries.some(entry => !entry.card.hidden);
  }

  for (const field of fields) {
    field.value = params.get(field.name) || "";
    if (field.tagName === "SELECT" && field.selectedIndex < 0) field.selectedIndex = 0;
    field.addEventListener("input", () => {
      if (field.value.trim()) params.set(field.name, field.value.trim());
      else params.delete(field.name);
      const query = params.toString();
      history.replaceState(history.state, "", window.location.pathname + (query ? "?" + query : "") + window.location.hash);
      applyFilters();
    });
  }

  filters.hidden = false;
  applyFilters();
}

document.addEventListener("DOMContentLoaded", initFelietony);
