document.getElementById("analyzeBtn").addEventListener("click", () => {
    const fileInput = document.getElementById("fileInput");
    const status = document.getElementById("statusMsg");
    const formData = new FormData();
  
    if (!fileInput.files.length) {
      status.textContent = "⚠️ Please select a CSV or Excel file.";
      status.className = "status error";
      return;
    }
  
    formData.append("file", fileInput.files[0]);
    status.textContent = "⏳ Uploading and analyzing dataset...";
    status.className = "status info";
  
    fetch("http://127.0.0.1:8000/upload", {
      method: "POST",
      body: formData,
    })
      .then((res) => res.json())
      .then((data) => {
        if (data.error) {
          status.textContent = "❌ " + data.error;
          status.className = "status error";
          return;
        }
  
        status.textContent = "✅ Analysis complete!";
        status.className = "status success";
  
        // === Update Stats ===
        document.getElementById("totalCount").textContent = data.total;
        document.getElementById("positiveCount").textContent = data.positive;
        document.getElementById("negativeCount").textContent = data.negative;
        document.getElementById("neutralCount").textContent = data.neutral;
  
        // === Update Keywords ===
        updateKeywords("positiveKeywords", data.top_positive);
        updateKeywords("negativeKeywords", data.top_negative);
  
        // === Build Keyword Chart ===
        drawKeywordChart(data.top_positive, data.top_negative);
  
        // === Sample Reviews ===
        loadSampleReviews();
  
        // === Sentiment Distribution ===
        drawSentimentChart(data);
      })
      .catch((err) => {
        console.error("Error:", err);
        status.textContent = "❌ Server error: " + err.message;
        status.className = "status error";
      });
  });
  
  // =============== Chart Builders ===============
  function drawSentimentChart(data) {
    const ctx = document.getElementById("sentimentChart").getContext("2d");
    if (window.sentimentChartInstance) window.sentimentChartInstance.destroy();
  
    window.sentimentChartInstance = new Chart(ctx, {
      type: "pie",
      data: {
        labels: ["Positive", "Negative", "Neutral"],
        datasets: [
          {
            data: [data.positive, data.negative, data.neutral],
            backgroundColor: ["#00b894", "#d63031", "#fdcb6e"],
          },
        ],
      },
      options: {
        responsive: true,
        plugins: { legend: { position: "bottom" } },
      },
    });
  }
  
  function drawKeywordChart(positiveKeywords, negativeKeywords) {
    const ctx = document.getElementById("keywordChart").getContext("2d");
    if (window.keywordChartInstance) window.keywordChartInstance.destroy();
  
    const posWords = positiveKeywords.map((k) => k[0]);
    const posValues = positiveKeywords.map((k) => k[1]);
    const negWords = negativeKeywords.map((k) => k[0]);
    const negValues = negativeKeywords.map((k) => k[1]);
  
    const labels = [...new Set([...posWords.slice(0, 10), ...negWords.slice(0, 10)])];
  
    window.keywordChartInstance = new Chart(ctx, {
      type: "bar",
      data: {
        labels: labels,
        datasets: [
          {
            label: "Positive Keywords",
            data: labels.map((word) => posValues[posWords.indexOf(word)] || 0),
            backgroundColor: "#00b894",
          },
          {
            label: "Negative Keywords",
            data: labels.map((word) => negValues[negWords.indexOf(word)] || 0),
            backgroundColor: "#d63031",
          },
        ],
      },
      options: {
        responsive: true,
        plugins: {
          legend: { position: "bottom" },
        },
        scales: {
          x: { ticks: { color: "#333" } },
          y: { beginAtZero: true },
        },
      },
    });
  }
  
  // =============== Keyword & Samples ===============
  function updateKeywords(elementId, keywords) {
    const container = document.getElementById(elementId);
    container.innerHTML = "";
  
    if (!keywords || keywords.length === 0) {
      container.textContent = "No keywords found";
      return;
    }
  
    keywords.forEach(([word, freq]) => {
      if (word.toLowerCase() !== "br") {
        const item = document.createElement("p");
        item.textContent = `${word} (${freq.toFixed(2)})`;
        container.appendChild(item);
      }
    });
  }
  
  function loadSampleReviews() {
    fetch("http://127.0.0.1:8000/insights")
      .then((res) => res.json())
      .then((data) => {
        const table = document.getElementById("sampleReviews");
        table.innerHTML = `
          <tr>
            <th>#</th>
            <th>Review Text</th>
            <th>Predicted Sentiment</th>
          </tr>`;
  
        let index = 1;
        const samples = [
          ...data.samples_positive.map((t) => ({ text: t, sentiment: "Positive" })),
          ...data.samples_neutral.map((t) => ({ text: t, sentiment: "Neutral" })),
          ...data.samples_negative.map((t) => ({ text: t, sentiment: "Negative" })),
        ];
  
        if (samples.length === 0) {
          table.innerHTML += `<tr><td colspan="3">No sample reviews available</td></tr>`;
          return;
        }
  
        samples.forEach((r) => {
          const tag =
            r.sentiment === "Positive"
              ? "tag positive"
              : r.sentiment === "Negative"
              ? "tag negative"
              : "tag neutral";
  
          table.innerHTML += `
            <tr>
              <td>${index++}</td>
              <td>${r.text}</td>
              <td><span class="${tag}">${r.sentiment}</span></td>
            </tr>`;
        });
      })
      .catch((err) => console.error("Sample load error:", err));
  }
  