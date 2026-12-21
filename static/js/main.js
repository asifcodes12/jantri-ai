import { CITIES, PAKISTAN_TZ } from "./cities.js";
import { requestReading } from "./api.js";
import { renderChart, renderReading, whatsAppLink } from "./render.js";

const $ = (id) => document.getElementById(id);

for (const city of Object.keys(CITIES)) {
  $("city").append(new Option(city, city));
}

function readForm() {
  const [lat, lon] = CITIES[$("city").value];
  return {
    birth: {
      name: $("name").value.trim() || "User",
      birth_date: $("date").value,
      birth_time: $("time").value || null,
      lat, lon, tz: PAKISTAN_TZ,
    },
    ayu_mode: $("ayu").checked,
  };
}

$("birth-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const button = $("submit");
  button.disabled = true;
  button.textContent = "Baba Ji soch rahe hain...";
  $("error").hidden = true;
  $("result").hidden = true;
  try {
    const payload = readForm();
    const { chart, text } = await requestReading(payload);
    renderChart(chart, $("chart"));
    renderReading(text, $("reading"));
    $("share").href = whatsAppLink(payload.birth.name, text);
    $("result").hidden = false;
  } catch (err) {
    $("error").textContent = err.message;
    $("error").hidden = false;
  } finally {
    button.disabled = false;
    button.textContent = "Kundli dekho";
  }
});
