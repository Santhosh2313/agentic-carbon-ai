from flask import Flask, request, jsonify
from flask_cors import CORS
from climate_agent import ClimateIntelligenceAgent

app = Flask(__name__)
CORS(app)

# Initialize Climate Intelligence Agent
climate_agent = ClimateIntelligenceAgent()

@app.route("/carbon", methods=["POST"])
def carbon_footprint():
    data = request.json
    electricity = float(data.get("electricity", 0))
    transport = float(data.get("transport", 0))

    carbon = (electricity * 0.82) + (transport * 0.21)

    if carbon < 100:
        recommendation = "Great! Keep using renewable energy and public transport."
    elif carbon < 300:
        recommendation = "Consider reducing electricity usage and car travel."
    else:
        recommendation = "High footprint! Switch to renewable energy and reduce fuel usage."

    return jsonify({
        "carbon_footprint": round(carbon, 2),
        "recommendation": recommendation
    })

@app.route("/behavior", methods=["POST"])
def behavior_tracker():
    data = request.json
    score = sum(10 for v in data.values() if v)
    return jsonify({"sustainability_score": score})

@app.route("/climate-intelligence", methods=["GET"])
def climate_intelligence():
    return jsonify(climate_agent.analyze_climate_risk())

# 🤖 Chatbot talks to Climate Agent
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").lower()

    if "climate" in user_message or "risk" in user_message or "temperature" in user_message:
        response = climate_agent.analyze_climate_risk()

        reply = (
            f"{response['context']}\n\n"
            f"{response['explanation']}\n\n"
            f"Recommendation:\n{response['recommendation']}"
        )
    else:
        reply = (
            "I can help you analyze climate risks, temperature trends, "
            "and sustainability actions. Try asking about climate risk."
        )

    return jsonify({"reply": reply})

@app.route("/agent-memory", methods=["GET"])
def agent_memory():
    return jsonify(climate_agent.get_memory())

if __name__ == "__main__":
    app.run(debug=True)
