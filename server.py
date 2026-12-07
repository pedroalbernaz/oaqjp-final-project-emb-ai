from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector
app = Flask("Emotion Detection")

@app.route("/")
def render_index_page():
    return render_template('index.html')

@app.route("/emotionDetector")
def emotion_detection():
    text = request.args.get("textToAnalyze")
    output = emotion_detector(text)
    return str(output)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)