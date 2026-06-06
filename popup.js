const API = "http://127.0.0.1:8000";

function loadEmail() {
    chrome.tabs.query({active: true, currentWindow: true}, (tabs) => {

        chrome.tabs.sendMessage(tabs[0].id, {action: "GET_EMAIL"}, (response) => {

            if (chrome.runtime.lastError) {
                document.getElementById("emailText").value =
                    "❌ Open Gmail and refresh";
                return;
            }

            if (!response || !response.email) {
                document.getElementById("emailText").value =
                    "❌ Open an email first";
                return;
            }

            document.getElementById("emailText").value = response.email;
        });
    });
}

async function summarize() {
    try {
        let text = document.getElementById("emailText").value;

        let res = await fetch(`${API}/summarize`, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({ email: text })
        });

        console.log("Response:", res);

        let data = await res.json();
        console.log("Data:", data);

        document.getElementById("output").innerText = data.summary;

    } catch (err) {
        console.error("ERROR:", err);
    }
}

async function generateReply() {
    let text = document.getElementById("emailText").value;

    let res = await fetch(`${API}/reply`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ email: text })
    });

    let data = await res.json();

    document.getElementById("output").innerText = data.reply;

    
    chrome.tabs.query({active: true, currentWindow: true}, (tabs) => {
        chrome.tabs.sendMessage(tabs[0].id, {
            action: "INSERT_REPLY",
            text: data.reply
        });
    });
}


function speak() {
    let text = document.getElementById("output").innerText;
    let speech = new SpeechSynthesisUtterance(text);
    speechSynthesis.speak(speech);
}

async function addToCalendar() {

    try {

        const emailText =
            document.getElementById("emailText").value;

        const response = await fetch(
            "http://127.0.0.1:8000/create-event",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },

                body: JSON.stringify({
                    email: emailText,
                }),
            }
        );

        // Check if backend failed
        if (!response.ok) {

            const errorText = await response.text();

            document.getElementById("output").innerText =
                "❌ Failed: " + errorText;

            return;
        }

        // Convert response into JSON
        const data = await response.json();

        document.getElementById("output").innerText =
            "✅ " + data.message;

    } catch (error) {

        document.getElementById("output").innerText =
            "❌ Error: " + error.message;
    }
}


async function detectSpam() {

    try {

        const emailText =
            document.getElementById("emailText").value;

        const response = await fetch(
            "http://127.0.0.1:8000/detect-spam",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },

                body: JSON.stringify({
                    email: emailText,
                }),
            }
        );

        const data = await response.json();

        document.getElementById("output").innerText =
            "Spam Status: " +
            data.label +
            " (" + data.score + ")";

    } catch (error) {

        document.getElementById("output").innerText =
            "❌ Error: " + error.message;
    }
}

document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("loadBtn").onclick = loadEmail;
    document.getElementById("summarizeBtn").onclick = summarize;
    document.getElementById("replyBtn").onclick = generateReply;
    document.getElementById("voiceBtn").onclick = speak;
    document.getElementById("calendarBtn").onclick = addToCalendar;
    document.getElementById("spamBtn").onclick = detectSpam;
});