function cell(tag, text) {
  const el = document.createElement(tag);
  el.textContent = text;
  return el;
}

export function renderChart(chart, container) {
  container.replaceChildren();
  const info = document.createElement("p");
  info.textContent = `Lagna: ${chart.lagna ?? "maloom nahi"} | Nakshatra: ${chart.moon_nakshatra}`;
  container.append(info);

  const table = document.createElement("table");
  const head = document.createElement("tr");
  ["Graha", "Rashi", "Degree", "Ghar"].forEach((h) => head.append(cell("th", h)));
  table.append(head);
  for (const [name, p] of Object.entries(chart.planets)) {
    const row = document.createElement("tr");
    [name, p.sign, p.degree, p.house ?? "-"].forEach((v) => row.append(cell("td", String(v))));
    table.append(row);
  }
  container.append(table);
}

export function renderReading(text, container) {
  container.textContent = text;
}

export function whatsAppLink(name, text) {
  const message = `Baba Ji ne ${name} ki kundli dekhi:\n\n${text}`;
  return `https://wa.me/?text=${encodeURIComponent(message)}`;
}
