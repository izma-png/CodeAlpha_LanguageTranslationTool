from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import uuid  # for unique filenames

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/translate", methods=["POST"])
def translate_text():
    data = request.get_json()
    text = data.get("text")
    src_lang = data.get("src_lang")
    dest_lang = data.get("dest_lang")

    try:
        translated = GoogleTranslator(source=src_lang, target=dest_lang).translate(text)
        return jsonify({"translated_text": translated})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/speak", methods=["POST"])
def speak_text():
    data = request.get_json()
    text = data.get("text")
    lang = data.get("lang")

    try:
        # Generate a unique filename to avoid overwriting
        filename = f"{uuid.uuid4().hex}.mp3"
        filepath = os.path.join("static", filename)

        # Generate TTS and save to /static/
        tts = gTTS(text=text, lang=lang)
        tts.save(filepath)

        # Return URL that frontend can use directly
        return jsonify({"audio_url": f"/static/{filename}"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # Ensure the static folder exists
    if not os.path.exists("static"):
        os.makedirs("static")
    app.run(debug=True)