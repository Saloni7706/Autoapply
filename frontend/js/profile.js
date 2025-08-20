document.addEventListener("DOMContentLoaded", function () {
  document.body.style.opacity = 1;
});

// Avatar Preview
const avatarUpload = document.getElementById("avatarUpload");
const avatarPreview = document.getElementById("avatarPreview");
if (avatarUpload && avatarPreview) {
  avatarUpload.addEventListener("change", function () {
    const reader = new FileReader();
    reader.onload = function (e) {
      avatarPreview.src = e.target.result;
    };
    reader.readAsDataURL(this.files[0]);
  });
}

// Resume File Display
const resumeUpload = document.getElementById("resumeUpload");
const resumeFileName = document.getElementById("resumeFileName");
if (resumeUpload && resumeFileName) {
  resumeUpload.addEventListener("change", function () {
    const fileName = this.files[0]?.name || "No file selected";
    resumeFileName.innerText = fileName;
  });
}

// Save Profile
const profileForm = document.getElementById("profileForm");
if (profileForm) {
  profileForm.addEventListener("submit", async function (e) {
    e.preventDefault();

    const name = document.getElementById("editName").value || "User";
    const resume = document.getElementById("resumeUpload").files[0];

    const formData = new FormData();
    formData.append("name", name);
    if (resume) formData.append("resume", resume);

    try {
      const res = await fetch("http://localhost:5000/upload-resume", {
        method: "POST",
        body: formData
      });

      const data = await res.json();
      if (res.ok) {
        alert("Profile updated successfully!");
        document.getElementById("username").innerText = name;
        document.getElementById("profileModal").classList.add("hidden");
      } else {
        alert("Error: " + data.message);
      }
    } catch (err) {
      console.error("Upload failed:", err);
      alert("Upload error.");
    }
  });
}

// Close Profile Modal
const closeBtn = document.querySelector(".close");
if (closeBtn) {
  closeBtn.addEventListener("click", function () {
    document.getElementById("profileModal").classList.add("hidden");
  });
}

// Logout Button
const logoutBtn = document.getElementById("logoutBtn");
if (logoutBtn) {
  logoutBtn.addEventListener("click", function () {
    console.log("Logout button clicked!");
    localStorage.clear();
    document.body.style.opacity = 0;
    setTimeout(() => {
      window.location.href = "login.html";
    }, 300);
  });
}