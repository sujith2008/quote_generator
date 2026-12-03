const generateBtn = document.getElementById("generateBtn");

const quoteElement = document.getElementById("quote");
const authorElement = document.getElementById("author");
const historyElement = document.getElementById("history");

// Generate new quote
generateBtn.addEventListener("click", async function () {

    generateBtn.disabled = true;
    generateBtn.textContent = "Loading...";

    try {
        const response = await fetch("/api/quote");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong");
        }

        quoteElement.textContent = `"${data.quote}"`;
        authorElement.textContent = "— " + data.author;

        loadHistory();

    } catch (error) {
        quoteElement.textContent = error.message;
        authorElement.textContent = "";
    }

    generateBtn.disabled = false;
    generateBtn.textContent = "Generate New Quote";
});


// Load quote history
async function loadHistory() {

    try {
        const response = await fetch("/api/history");
        const quotes = await response.json();

        historyElement.innerHTML = "";

        if (quotes.length === 0) {
            historyElement.textContent = "No quotes yet.";
            return;
        }

        quotes.forEach(function(item) {

            const box = document.createElement("div");
            box.className = "history-item";

            const quote = document.createElement("p");
            quote.textContent = '"' + item.quote + '"';

            const author = document.createElement("h4");
            author.textContent = "— " + item.author;

            box.appendChild(quote);
            box.appendChild(author);

            historyElement.appendChild(box);

        });

    } catch (error) {
        historyElement.textContent = "Unable to load history.";
    }
}


// Load saved history when page opens
loadHistory();
