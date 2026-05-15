/* ── THEME ────────────────────────────────────────────────────── */
const html = document.documentElement;
const themeBtn = document.getElementById("theme-toggle");

function setTheme(dark) {
  html.setAttribute("data-theme", dark ? "dark" : "light");
  themeBtn.textContent = dark ? "☀️" : "🌙";
  localStorage.setItem("theme", dark ? "dark" : "light");
}

(function initTheme() {
  const saved = localStorage.getItem("theme");
  const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
  setTheme(saved ? saved === "dark" : prefersDark);
})();

themeBtn.addEventListener("click", () => {
  setTheme(html.getAttribute("data-theme") !== "dark");
});

/* ── SIDEBAR COLLAPSE ─────────────────────────────────────────── */
const sidebar = document.getElementById("sidebar");
const collapseBtn = document.getElementById("collapse-btn");
const mobileBtn   = document.getElementById("mobile-menu-btn");

collapseBtn?.addEventListener("click", () => {
  sidebar.classList.toggle("collapsed");
  localStorage.setItem("sidebar-collapsed", sidebar.classList.contains("collapsed"));
});

if (localStorage.getItem("sidebar-collapsed") === "true") {
  sidebar.classList.add("collapsed");
}

mobileBtn?.addEventListener("click", () => {
  sidebar.classList.toggle("mobile-open");
});

/* Close mobile sidebar on nav item click */
document.querySelectorAll(".nav-item").forEach(el => {
  el.addEventListener("click", () => sidebar.classList.remove("mobile-open"));
});

/* ── RUN TOOL ─────────────────────────────────────────────────── */
const runBtn   = document.getElementById("run-btn");
const output   = document.getElementById("output");
const errorMsg = document.getElementById("error-msg");
const copyBtn  = document.getElementById("copy-btn");

function collectInputs() {
  const payload = {};
  INPUTS.forEach(inp => {
    const el = document.getElementById(`input-${inp.id}`);
    if (el) payload[inp.id] = el.value;
  });
  return payload;
}

function showError(msg) {
  errorMsg.textContent = msg;
  errorMsg.classList.remove("hidden");
  output.textContent = "";
}

function showResult(text) {
  errorMsg.classList.add("hidden");
  output.textContent = text;
}

async function runTool() {
  runBtn.classList.add("loading");
  runBtn.disabled = true;
  runBtn.textContent = "Running…";

  try {
    const res = await fetch(`/api/${TOOL_ID}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(collectInputs()),
    });
    const data = await res.json();
    if (data.error) {
      showError(data.error);
    } else {
      showResult(data.result);
    }
  } catch (e) {
    showError("Request failed: " + e.message);
  } finally {
    runBtn.classList.remove("loading");
    runBtn.disabled = false;
    runBtn.textContent = "Run →";
  }
}

runBtn?.addEventListener("click", runTool);

/* Run on Ctrl/Cmd+Enter in any textarea */
document.addEventListener("keydown", e => {
  if ((e.ctrlKey || e.metaKey) && e.key === "Enter") runTool();
});

/* ── COPY ─────────────────────────────────────────────────────── */
copyBtn?.addEventListener("click", () => {
  const text = output.textContent;
  if (!text) return;
  navigator.clipboard.writeText(text).then(() => {
    copyBtn.textContent = "Copied!";
    copyBtn.classList.add("copied");
    setTimeout(() => {
      copyBtn.textContent = "Copy";
      copyBtn.classList.remove("copied");
    }, 1800);
  });
});
