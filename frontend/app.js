const API_BASE = "http://localhost:8000";

async function loadCourses() {
  const status = document.getElementById("status");
  try {
    const response = await fetch(`${API_BASE}/courses`);
    const courses = await response.json();
    document.getElementById("courses").innerHTML =
      courses.map(c => `<li>${c.title}</li>`).join("");
  } catch (error) {
    status.textContent = `Error: ${error.message}`;
  }
}

loadCourses();