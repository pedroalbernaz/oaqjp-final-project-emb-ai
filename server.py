"""Emotion Detection module"""
from flask import Flask, request, render_template
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detection")

@app.route("/")
def render_index_page():
    """the root route should return the home page, a form"""
    return render_template('index.html')

@app.route("/emotionDetector")
def emotion_detector_endpoint():
    """this route should return the response of emotion_detector"""
    text = request.args.get("textToAnalyze")
    output = emotion_detector(text)
    if output["status"] == 400:
        return "Invalid text! Please try again!"
    return str(output["output"])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
