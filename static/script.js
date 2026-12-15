// LOAD AGRICULTURE NEWS

function loadNews() {

    fetch('/get_news')

        .then(response => response.json())

        .then(data => {

            let newsDiv = document.getElementById("news");

            let loading = document.getElementById("loading");

            newsDiv.innerHTML = "";

            loading.innerText = "";

            if (!data.articles || data.articles.length === 0) {

                loading.innerText =
                    data.error || "No news available";

                return;

            }

            data.articles.forEach(article => {

                let card = document.createElement("div");

                card.className = "card";

                let img = document.createElement("img");

                img.src = article.urlToImage ||
                    "https://placehold.co/400x200?text=Agriculture+News";

                img.alt = "Agriculture news";

                let content = document.createElement("div");

                content.className = "content";

                let title = document.createElement("h3");

                title.textContent = article.title || "No title";

                let description = document.createElement("p");

                description.textContent =
                    article.description || "No description available";

                let link = document.createElement("a");

                link.href = article.url || "#";

                link.target = "_blank";

                link.rel = "noopener noreferrer";

                link.textContent = "Read More →";

                content.appendChild(title);

                content.appendChild(description);

                content.appendChild(link);

                card.appendChild(img);

                card.appendChild(content);

                newsDiv.appendChild(card);

            });

        })

        .catch(error => {

            console.log(error);

            document.getElementById("loading").innerText =
                "Error loading news";

        });

}

// LIVE CROP PRICE

function getCropPrices() {

    let crop = document.getElementById("crop").value.trim();

    let message = document.getElementById("price-message");

    let trend = document.getElementById("trend");

    if (crop === "") {

        alert("Please enter crop name");

        return;

    }

    message.innerText = "Fetching crop prices...";

    trend.innerText = "Trend: -";

    fetch(`/live_crop_price?crop=${encodeURIComponent(crop)}`)

        .then(response => response.json().then(data => ({

            ok: response.ok,

            data: data

        })))

        .then(result => {

            let data = result.data;

            if (!result.ok) {

                throw new Error(data.error || "Unable to fetch prices");

            }

            document.getElementById("min").innerText =
                "₹" + data.min;

            document.getElementById("max").innerText =
                "₹" + data.max;

            document.getElementById("modal").innerText =
                "₹" + data.modal;

            if (data.trend === "UP") {

                trend.innerText = "🔼 Price Increasing";

                trend.style.color = "green";

            }

            else if (data.trend === "DOWN") {

                trend.innerText = "🔽 Price Decreasing";

                trend.style.color = "red";

            }

            else {

                trend.innerText = "➖ No Change";

                trend.style.color = "gray";

            }

            message.innerText = "Crop price details loaded successfully.";

        })

        .catch(error => {

            message.innerText = error.message;

            document.getElementById("min").innerText = "-";

            document.getElementById("max").innerText = "-";

            document.getElementById("modal").innerText = "-";

            trend.innerText = "Trend: -";

        });

}

// LOAD NEWS WHEN PAGE OPENS

loadNews();