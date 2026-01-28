const form = document.getElementById("research-form");
const taskEl = document.getElementById("task");
const turnsEl = document.getElementById("turns");
const execEl = document.getElementById("exec");
const statusEl = document.getElementById("status");

const researchEl = document.getElementById("research");
const analysisEl = document.getElementById("analysis");
const finalEl = document.getElementById("final");

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const task = taskEl.value.trim();
  const turns = Number(turnsEl.value);
  const exec = !!execEl.checked;
  if (!task) {
    statusEl.textContent = "Enter a task to run.";
    return;
  }
  statusEl.textContent = "Running…";
  researchEl.textContent = "";
  analysisEl.textContent = "";
  finalEl.textContent = "";
  try {
    const res = await fetch("/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ task, turns, exec }),
    });
    const data = await res.json();
    if (!res.ok) {
      statusEl.textContent = data?.error || "Error running pipeline.";
      return;
    }
    researchEl.textContent = data?.research_summary || "(empty)";
    analysisEl.textContent = data?.analysis_summary || "(empty)";
    finalEl.textContent = data?.final_report || "(empty)";
    const warning = data?.warning || "";
    statusEl.textContent = warning ? `Done • ${warning}` : "Done";
  } catch (err) {
    statusEl.textContent = `Network error: ${err}`;
  }
});

window.addEventListener("DOMContentLoaded", () => {
  taskEl.value =
    "Compare LLM agent frameworks and recommend one for a small team.";
});

// Paper planning & writing
const paperForm = document.getElementById("paper-form");
const styleEl = document.getElementById("style");
const venueEl = document.getElementById("venue");
const wordsEl = document.getElementById("words");
const planBtn = document.getElementById("plan-btn");
const writeBtn = document.getElementById("write-btn");
const downloadBtn = document.getElementById("download-btn");
const paperStatusEl = document.getElementById("paper-status");
const outlineEl = document.getElementById("outline");
const paperEl = document.getElementById("paper");

planBtn.addEventListener("click", async () => {
  const task = taskEl.value.trim();
  const final_report = finalEl.textContent.trim();
  const style = styleEl.value || "";
  const target_venue = venueEl.value.trim();
  const words = wordsEl.value.trim() ? Number(wordsEl.value.trim()) : undefined;
  if (!task) {
    paperStatusEl.textContent = "Enter a task first, then run research.";
    return;
  }
  paperStatusEl.textContent = "Planning outline…";
  try {
    const res = await fetch("/paper/plan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ task, final_report, style, target_venue, words }),
    });
    const data = await res.json();
    if (!res.ok) {
      paperStatusEl.textContent = data?.error || "Error planning outline.";
      return;
    }
    outlineEl.value = data?.outline || "";
    const warning = data?.warning || "";
    paperStatusEl.textContent = warning ? `Planned • ${warning}` : "Planned";
  } catch (err) {
    paperStatusEl.textContent = `Network error: ${err}`;
  }
});

writeBtn.addEventListener("click", async () => {
  const outline = outlineEl.value.trim();
  const style = styleEl.value || "";
  const words = wordsEl.value.trim() ? Number(wordsEl.value.trim()) : undefined;
  if (!outline) {
    paperStatusEl.textContent = "Generate or paste an outline first.";
    return;
  }
  paperStatusEl.textContent = "Writing manuscript…";
  try {
    const res = await fetch("/paper/write", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ outline, style, words }),
    });
    const data = await res.json();
    if (!res.ok) {
      paperStatusEl.textContent = data?.error || "Error writing paper.";
      return;
    }
    paperEl.value = data?.paper || "";
    const warning = data?.warning || "";
    paperStatusEl.textContent = warning ? `Written • ${warning}` : "Written";
  } catch (err) {
    paperStatusEl.textContent = `Network error: ${err}`;
  }
});

downloadBtn.addEventListener("click", () => {
  const md = paperEl.value.trim();
  if (!md) {
    paperStatusEl.textContent = "Write the paper first.";
    return;
  }
  const blob = new Blob([md], { type: "text/markdown" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "paper.md";
  a.click();
  URL.revokeObjectURL(url);
  paperStatusEl.textContent = "Downloaded paper.md";
});
