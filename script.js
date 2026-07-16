document.addEventListener("DOMContentLoaded", () => {
  console.log("JS LOADED");

  const tempEl = document.getElementById("temp");
  const noiseEl = document.getElementById("noise");
  const lightEl = document.getElementById("light");
  const eventEl = document.getElementById("event");
  const btn = document.getElementById("modeBtn");

  async function fetchAtriumData() {
    try {
      const response = await fetch("http://127.0.0.1:8000/atrium-status");
      const data = await response.json();

      tempEl.textContent =
        data.temperature !== null ? data.temperature + "°C" : "N/A";

      noiseEl.textContent = data.noise || "Unknown";
      lightEl.textContent = data.light || "Unknown";
      eventEl.textContent = data.recommendation || "None";
    } catch (error) {
      console.error("FETCH ERROR:", error);

      tempEl.textContent = "Error";
      noiseEl.textContent = "Error";
      lightEl.textContent = "Error";
      eventEl.textContent = "Error";
    }
    const mascot = document.getElementById("mascot");

    if (data.category === "study") {
      mascot.src = "assets/study.png";
    } else if (data.category === "event") {
      mascot.src = "assets/event.png";
    } else {
      mascot.src = "assets/leisure.png";
    }

    const messageEl = document.getElementById("message");

    if (data.category === "study") {
      messageEl.textContent = "📚 Quiet time! Perfect for studying.";
    } else if (data.category === "event") {
      messageEl.textContent = "🎉 Something is happening! Join the fun.";
    } else {
      messageEl.textContent = "😌 Relax and enjoy the space.";
    }
  }

  fetchAtriumData();
  setInterval(fetchAtriumData, 5000);

  // 🌙 FIXED BUTTON
  if (btn) {
    btn.addEventListener("click", () => {
      document.body.classList.toggle("night");

      btn.textContent = document.body.classList.contains("night") ? "🌞" : "🌙";
    });
  }
});
