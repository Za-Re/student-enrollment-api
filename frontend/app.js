const API_BASE = window.API_BASE;

let token = null;   // memory only: gone on reload, never in localStorage

const statusEl = document.getElementById("status");

function showStatus(message) {
  statusEl.textContent = message;
}

async function api(path, options = {}) {
  const headers = {};
  if (options.body) headers["Content-Type"] = "application/json";
  if (token) headers.Authorization = `Bearer ${token}`;
  const response = await fetch(`${API_BASE}${path}`, { ...options, headers });
  const body = await response.json().catch(() => null);
  if (!response.ok) {
    const detail = typeof body?.detail === "string" ? body.detail : JSON.stringify(body?.detail);
    throw new Error(`${response.status}: ${detail}`);
  }
  return body;
}

async function loadCourses() {
  try {
    const courses = await api("/courses");
    const list = document.getElementById("courses");
    list.replaceChildren(...courses.map(c => {
      const li = document.createElement("li");
      li.textContent = c.title;
      return li;
    }));
  } catch (error) {
    showStatus(`Error: ${error.message}`);
  }
}

document.getElementById("login-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const username = document.getElementById("username").value;
  const password = document.getElementById("password");
  try {
    const data = await api("/auth/login", {
      method: "POST",
      body: JSON.stringify({ username, password: password.value }),
    });
    token = data.access_token;
    password.value = "";
    showStatus(`Logged in as ${username}`);
  } catch (error) {
    showStatus(`Login failed: ${error.message}`);
  }
});

document.getElementById("logout").addEventListener("click", () => {
  token = null;
  showStatus("Logged out");
});

loadCourses();