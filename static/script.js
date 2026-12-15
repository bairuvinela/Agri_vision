
/* =====================================
   FEATURE 1: LOCATION-BASED CROP PREDICTION
===================================== */

function getMyLocationFeature1() {

    const output = document.getElementById("output-f1");
    const btnText = document.getElementById("btn-text-f1");
    const loadingText = document.getElementById("loading-text-f1");
    const loader = document.getElementById("loader-f1");
    const button = document.getElementById("detect-btn");

    function resetBtn() {
        btnText.style.display = "inline";
        loadingText.style.display = "none";
        loader.style.display = "none";
        button.disabled = false;
    }

    btnText.style.display = "none";
    loadingText.style.display = "inline";
    loader.style.display = "inline-block";
    button.disabled = true;

    output.innerHTML = "";

    if (!navigator.geolocation) {
        output.textContent = "Geolocation is not supported by your browser.";
        resetBtn();
        return;
    }

    navigator.geolocation.getCurrentPosition(

        function(position) {

            const lat = position.coords.latitude;
            const lon = position.coords.longitude;

            fetch("/run-feature1", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    latitude: lat,
                    longitude: lon
                })

            })

            .then(async response => {

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(data.error || "Prediction failed");
                }

                return data;

            })

            .then(data => {

                resetBtn();

                output.innerHTML = `

                    <div class="result-container">

                        <p>📍 <b>${escapeHTML(data.district)}</b></p>

                        <div class="stats-row">

                            <div class="stat-card">
                                <small>Temperature</small>
                                <br>
                                <b>${Number(data.temperature)}°C</b>
                            </div>

                            <div class="stat-card">
                                <small>Humidity</small>
                                <br>
                                <b>${Number(data.humidity)}%</b>
                            </div>

                            <div class="stat-card">
                                <small>Rainfall</small>
                                <br>
                                <b>${Number(data.rainfall)} mm</b>
                            </div>

                        </div>

                        <div class="prediction-box">

                            <div style="font-size:12px;font-weight:800;color:#4caf50">
                                Recommended Crop
                            </div>

                            <span class="crop-name">
                                ${escapeHTML(data.predicted_crop)}
                            </span>

                            <div class="suitability-tag">
                                ${escapeHTML(data.suitability)}
                            </div>

                        </div>

                        <div class="tips-box">

                            <h4>🌱 Quick Tips</h4>

                            <ul>
                                <li>Monitor soil moisture regularly.</li>
                                <li>Check local weather forecasts before irrigation.</li>
                                <li>Consider soil nutrients and seasonal conditions before planting.</li>
                            </ul>

                        </div>

                    </div>

                `;

            })

            .catch(error => {

                resetBtn();

                output.innerHTML = `
                    <p style="color:red;">
                        ${escapeHTML(error.message)}
                    </p>
                `;

            });

        },

        function(error) {

            resetBtn();

            let message = "Unable to detect your location.";

            if (error.code === 1) {
                message = "Location permission denied. Please allow location access.";
            } else if (error.code === 2) {
                message = "Your current location is unavailable.";
            } else if (error.code === 3) {
                message = "Location request timed out. Please try again.";
            }

            output.textContent = message;

        },

        {
            enableHighAccuracy: true,
            timeout: 15000,
            maximumAge: 0
        }

    );
}


/* HTML escaping for dynamic text */

function escapeHTML(value) {

    return String(value ?? "").replace(/[&<>"']/g, function(char) {

        return {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#039;"
        }[char];

    });

}


/* =====================================
   FEATURE 2: LIVE AGRICULTURE NEWS
===================================== */

function loadNews() {

    const newsContainer = document.getElementById("news");
    const loading = document.getElementById("loading");

    loading.style.display = "block";
    loading.textContent = "Loading latest agriculture news...";

    fetch("/get_news")

        .then(async response => {

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Unable to load news");
            }

            return data;

        })

        .then(data => {

            loading.style.display = "none";

            newsContainer.innerHTML = "";

            if (!data.articles || data.articles.length === 0) {
                loading.style.display = "block";
                loading.textContent = "No agriculture news available.";
                return;
            }

            data.articles.forEach(article => {

                const card = document.createElement("div");

                card.className = "news-card";

                const image = article.urlToImage
                    ? escapeHTML(article.urlToImage)
                    : "";

                const title = escapeHTML(article.title);
                const description = escapeHTML(
                    article.description || "Read the complete article for more details."
                );

                const url = article.url || "#";

                card.innerHTML = `

                    ${image ? `
                        <img src="${image}" alt="Agriculture news"
                             onerror="this.style.display='none'">
                    ` : ""}

                    <div class="news-content">

                        <h3>${title}</h3>

                        <p>${description}</p>

                        <a href="#" target="_blank" rel="noopener noreferrer">
                            Read More →
                        </a>

                    </div>

                `;

                const link = card.querySelector("a");

                if (url.startsWith("https://") || url.startsWith("http://")) {
                    link.href = url;
                } else {
                    link.removeAttribute("href");
                    link.textContent = "Article link unavailable";
                }

                newsContainer.appendChild(card);

            });

        })

        .catch(error => {

            loading.style.display = "block";
            loading.textContent = "Error loading news: " + error.message;

        });

}


/* Load news when page opens */

document.addEventListener("DOMContentLoaded", function() {

    loadNews();

});
