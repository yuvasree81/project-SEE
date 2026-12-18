"use strict";

const historyList = document.getElementById("analysis-history");
const historyStatus = document.getElementById("history-status");
const databaseStatus = document.getElementById("database-status");
const clearButton = document.getElementById("clear-history");

function renderHistory(records) {
  historyList.replaceChildren();
  for (const record of records) {
    const item = document.createElement("li");
    const heading = document.createElement("h3");
    const labels = {
      vision: "Image question",
      ocr: "Text recognition",
      object_detection: "Visible object identification",
      scene_description: "Scene description",
    };
    heading.textContent = labels[record.analysis_type] || "Image question";
    const timestamp = document.createElement("time");
    timestamp.dateTime = record.timestamp;
    timestamp.textContent = new Date(record.timestamp).toLocaleString();
    const status = document.createElement("p");
    status.textContent = `Processing status: ${record.processing_status}`;
    const question = document.createElement("p");
    question.textContent = record.question;
    const summary = document.createElement("p");
    summary.textContent = record.result_summary;
    item.append(heading, timestamp, status, question, summary);
    historyList.append(item);
  }
  clearButton.disabled = records.length === 0;
  historyStatus.textContent = records.length
    ? `${records.length} saved analysis record(s).`
    : "No saved analysis records. Enable history saving in Settings to retain text results.";
}

async function loadHistory() {
  try {
    const [healthResponse, historyResponse] = await Promise.all([
      fetch("/api/database/status", { cache: "no-store" }),
      fetch("/api/history", { cache: "no-store" }),
    ]);
    const health = await healthResponse.json();
    const history = await historyResponse.json();
    if (!healthResponse.ok || !historyResponse.ok) {
      throw new Error(history.error || health.message || "Database records are unavailable.");
    }
    databaseStatus.textContent = health.status === "connected"
      ? "Database connection is active."
      : "Database connection is unavailable.";
    databaseStatus.lang = "en";
    renderHistory(history.history);
  } catch (error) {
    databaseStatus.textContent = "Database connection is unavailable.";
    historyStatus.textContent = error.message || "History could not be loaded.";
    clearButton.disabled = true;
  }
}

clearButton.addEventListener("click", async () => {
  if (!window.confirm("Clear all saved analysis history? This cannot be undone.")) {
    return;
  }
  clearButton.disabled = true;
  try {
    const response = await fetch("/api/history", {
      method: "DELETE",
      cache: "no-store",
    });
    const result = await response.json();
    if (!response.ok) {
      throw new Error(result.error || "History could not be cleared.");
    }
    renderHistory([]);
    historyStatus.textContent = "Analysis history cleared.";
  } catch (error) {
    historyStatus.textContent = error.message || "History could not be cleared.";
    clearButton.disabled = historyList.childElementCount === 0;
  }
});

loadHistory();
