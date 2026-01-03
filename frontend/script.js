const API_BASE = "http://127.0.0.1:5000";

/* Theme */
function toggleTheme() {
    document.body.classList.toggle("dark");
    document.body.classList.toggle("light");
}

/* Carbon */
function calculateCarbon() {
    fetch(`${API_BASE}/carbon`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            electricity: electricity.value,
            transport: transport.value
        })
    })
    .then(res => res.json())
    .then(data => {
        carbonResult.innerText =
            `Carbon Footprint: ${data.carbon_footprint} kg CO₂\n${data.recommendation}`;
    });
}

/* Behavior */
function trackBehavior() {
    fetch(`${API_BASE}/behavior`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            recycle: recycle.checked,
            bike: bike.checked,
            solar: solar.checked
        })
    })
    .then(res => res.json())
    .then(data => {
        behaviorResult.innerText =
            `Sustainability Score: ${data.sustainability_score}`;
    });
}

/* Climate Intelligence */
function getClimateIntelligence() {
    fetch(`${API_BASE}/climate-intelligence`)
    .then(res => res.json())
    .then(data => {
        climateAIResult.innerText =
`Predicted Temp: ${data.predicted_temperature} °C
Risk: ${data.risk_level}

${data.context}

${data.explanation}

Recommendation:
${data.recommendation}`;
    });
}

/* Chatbot */
function toggleChat() {
    const chat = document.getElementById("chatbot");
    chat.style.display = chat.style.display === "flex" ? "none" : "flex";
}

function sendMessage() {
    const input = document.getElementById("chatInput");
    const chatBody = document.getElementById("chatBody");

    if (!input.value) return;

    const userText = input.value;
    chatBody.innerHTML += `<div class="user-msg">${userText}</div>`;
    input.value = "";

    fetch(`${API_BASE}/chat`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ message: userText })
    })
    .then(res => res.json())
    .then(data => {
        chatBody.innerHTML += `<div class="bot-msg">${data.reply}</div>`;
        chatBody.scrollTop = chatBody.scrollHeight;
    });
}
