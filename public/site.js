(async () => {
  const input = document.querySelector("#tapeSearch");
  if (!input) return;

  const cards = [...document.querySelectorAll(".tape-card")];
  const count = document.querySelector("#visibleCount");
  const empty = document.querySelector("#noResults");
  let debounce;

  function search(value) {
    const terms = value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    return cards.filter(card => terms.every(term => card.dataset.search.includes(term)));
  }

  function showResults(value) {
    const matches = new Set(search(value));
    for (const card of cards) card.hidden = !matches.has(card);
    count.textContent = matches.size + " TAPES SHOWN";
    empty.hidden = matches.size !== 0;
    return matches.size;
  }

  const initialQuery = new URL(window.location.href).searchParams.get("q");
  if (initialQuery) {
    input.value = initialQuery;
    showResults(initialQuery);
  }

  input.addEventListener("input", () => {
    const query = input.value.trim().toLocaleLowerCase();
    const shown = showResults(query);
    clearTimeout(debounce);
    if (query.length >= 3) {
      debounce = setTimeout(() => window.VHSArkMetrics?.search(query, shown), 900);
    }
  });

  // Browser agents read the same catalog cards that visitors see.
  if (typeof document.modelContext?.registerTool !== "function") return;
  const pageSize = 20;
  const tool = {
    name: "search_tape_catalog",
    description: "Search the VHS Ark catalog by title, category, year or description. Returns up to 20 film entry links per page.",
    annotations: { readOnlyHint: true, untrustedContentHint: true },
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Words to match in a tape entry." },
        offset: { type: "integer", minimum: 0, description: "Number of matches to skip (default 0)." }
      },
      required: ["query"],
      additionalProperties: false
    },
    async execute({ query, offset = 0 }) {
      if (typeof query !== "string" || !Number.isSafeInteger(offset) || offset < 0) {
        throw new TypeError("Supply a text query and a nonnegative integer offset.");
      }
      const matches = search(query);
      const results = matches.slice(offset, offset + pageSize).map(card => ({
        title: card.querySelector(".card-title").textContent,
        url: card.href
      }));
      return {
        total: matches.length,
        results,
        nextOffset: offset + results.length < matches.length ? offset + results.length : null
      };
    }
  };
  // Browsers or embedding documents may disable this optional API by policy.
  try {
    await document.modelContext.registerTool(tool);
  } catch (error) {
    console.debug("VHS Ark catalog tool unavailable", error);
  }
})();
