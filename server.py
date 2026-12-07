from flask import Flask, request, render_template, jsonify
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detection")

@app.route("/")
def render_index_page():
    return render_template('index.html')

@app.route("/emotionDetector")
def emotion_detector_endpoint():
    text = request.args.get("textToAnalyze")
    output = emotion_detector(text)
    if output["status"] == 400:
        return str({
            "anger": None, 
            "disgust": None, 
            "fear": None, 
            "joy": None, 
            "sadness": None, 
            "dominant_emotion": None
        })
    return str(output["output"])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)