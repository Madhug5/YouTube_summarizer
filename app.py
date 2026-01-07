from flask import Flask, request, jsonify
from flask_cors import CORS
from summarizer import summarize_video

app = Flask(__name__)
CORS(app)  # allow frontend requests

@app.route("/")
def home():
    return "YouTube Summarizer is live 🚀"

@app.route("/summarize", methods=["POST"])
def summarize():
    data = request.get_json()
    youtube_url = data.get("url")

    if not youtube_url:
        return jsonify({"error": "No URL provided"}), 400

    try:
        summary = summarize_video(youtube_url)
        return jsonify({"summary": summary})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# IMPORTANT for Hugging Face Spaces
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)