from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.get("/")
def hello():
    return jsonify({
        "message": "Hello from the GitOps demo!",
        "version": os.getenv("IMAGE_TAG", "dev"),
        "note": "Edit this message, push to GitHub, and watch Argo CD deploy it."
    })

@app.get("/healthz")
def health():
    return jsonify({"ok": True})

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)
