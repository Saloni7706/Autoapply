// Greeting based on login time
function getGreeting() {
  const hour = new Date().getHours();
  if (hour < 12) return "🌅 Good Morning!";
  else if (hour < 18) return "🌞 Good Afternoon!";
  else return "🌙 Good Evening!";
}
document.getElementById("greeting").innerText = getGreeting();

// Dark Mode Toggle
const toggle = document.getElementById("darkToggle");
toggle.onclick = () => {
  document.body.classList.toggle("dark");
  localStorage.setItem("theme", document.body.classList.contains("dark") ? "dark" : "light");
};
// Apply saved theme on load
if (localStorage.getItem("theme") === "dark") {
  document.body.classList.add("dark");
}

// Edit Profile Modal Logic
const modal = document.getElementById("profileModal");
document.getElementById("editProfileBtn").onclick = () => modal.classList.remove("hidden");
document.querySelector(".close").onclick = () => modal.classList.add("hidden");

document.getElementById("profileForm").addEventListener("submit", (e) => {
  e.preventDefault();
  const name = document.getElementById("editName").value;
  document.getElementById("username").innerText = name || "User";
  modal.classList.add("hidden");
});

// Save Job Logic (Dynamic)
document.addEventListener("click", (e) => {
  if (e.target.classList.contains("save-btn")) {
    const btn = e.target;
    const saved = btn.innerText.includes("💖");
    btn.innerText = saved ? "❤️ Save" : "💖 Saved";
    btn.classList.toggle("saved");
    // Optional: Store this state in backend or localStorage
  }
});
