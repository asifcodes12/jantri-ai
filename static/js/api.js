export async function requestReading(payload) {
  const response = await fetch("/api/reading", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || data.detail?.[0]?.msg || "Kuch ghalat hua");
  return data;
}
