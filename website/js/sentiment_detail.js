const API_BASE = "http://127.0.0.1:8000";

function getQueryParam(name) {
  return new URLSearchParams(window.location.search).get(name);
}

async function loadInsights() {
  const sentiment = getQueryParam("sentiment") || "all";
  try {
    const res = await fetch(`${API_BASE}/insights`);
    if (!res.ok) {
      document.getElementById("messageArea").textContent = "No data available. Upload dataset from dashboard first.";
      return;
    }
    const data = await res.json();

    // data: { top_positive, top_negative, top_neutral, samples_positive, samples_negative, samples_neutral }
    renderBar("posChart", data.top_positive, "#00b894");
    renderBar("negChart", data.top_negative, "#d63031");
    renderBar("neuChart", data.top_neutral, "#fdcb6e");

    fillSamples("posSamples", data.samples_positive, "positive");
    fillSamples("negSamples", data.samples_negative, "negative");
    fillSamples("neuSamples", data.samples_neutral, "neutral");

    // show only requested sentiment
    if (sentiment !== "all") {
      if (sentiment !== "positive") document.getElementById("positiveSection").style.display = "none";
      if (sentiment !== "negative") document.getElementById("negativeSection").style.display = "none";
      if (sentiment !== "neutral") document.getElementById("neutralSection").style.display = "none";
    }
  } catch (err) {
    document.getElementById("messageArea").textContent = "Error fetching insights: " + err.message;
    console.error(err);
  }
}

function renderBar(canvasId, pairs, color) {
  // pairs = [ [keyword, score], ... ]
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  const labels = pairs.map(p => p[0]);
  const values = pairs.map(p => p[1]);
  new Chart(ctx, {
    type: "bar",
    data: { labels, datasets: [{ data: values, backgroundColor: color }] },
    options: { indexAxis: "y", responsive: true, plugins: { legend: { display: false } } }
  });
}

function fillSamples(tbodyId, samples, sentiment) {
  const tbody = document.getElementById(tbodyId);
  if (!tbody) return;
  tbody.innerHTML = (samples || []).slice(0, 12).map((r, i) => `
    <tr>
      <td>${i+1}</td>
      <td>${escapeHtml(r)}</td>
      <td><span class="tag ${sentiment}">${sentiment}</span></td>
    </tr>
  `).join("");
}

function escapeHtml(text) {
  if (!text) return "";
  return text.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");
}

loadInsights();
