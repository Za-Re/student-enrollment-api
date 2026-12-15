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
      li.textContent = `#${c.id} ${c.title}`;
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
  document.getElementById("report").replaceChildren();
  for (const id of ["report-status", "student-result", "enroll-result"]) {
    document.getElementById(id).textContent = "";
  }
  showStatus("Logged out");
});

document.getElementById("student-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const result = document.getElementById("student-result");
  const nameInput = document.getElementById("student-name");
  try {
    const student = await api("/students", {
      method: "POST",
      body: JSON.stringify({ name: nameInput.value }),
    });
    result.textContent = `Created student #${student.id} ${student.name}`;
    nameInput.value = "";
  } catch (error) {
    result.textContent = `Error: ${error.message}`;
  }
});

document.getElementById("enroll-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const result = document.getElementById("enroll-result");
  try {
    await api("/enrollments", {
      method: "POST",
      body: JSON.stringify({
        student_id: Number(document.getElementById("enroll-student").value),
        course_id: Number(document.getElementById("enroll-course").value),
      }),
    });
    result.textContent = "Enrolled";
  } catch (error) {
    result.textContent = `Error: ${error.message}`;
  }
});

document.getElementById("report-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const status = document.getElementById("report-status");
  const list = document.getElementById("report");
  const id = document.getElementById("report-student").value;
  try {
    const rows = await api(id ? `/reports/enrollments?student_id=${id}` : "/reports/enrollments");
    list.replaceChildren(...rows.map(r => {
      const li = document.createElement("li");
      li.textContent = `${r.student_name} – ${r.course_title}`;
      return li;
    }));
    status.textContent = rows.length ? "" : "No enrollments";
  } catch (error) {
    list.replaceChildren();
    status.textContent = `Error: ${error.message}`;
  }
});

loadCourses();