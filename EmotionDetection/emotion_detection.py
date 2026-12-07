import requests
import json

def emotion_detector(text_to_analyze: str):
    url = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    payload = {"raw_document": {"text": text_to_analyze}}
    res = requests.post(url, json=payload, headers=headers, timeout=10)
    if res.status_code == 400:
        return {
            "anger": None, 
            "disgust": None, 
            "fear": None, 
            "joy": None, 
            "sadness": None, 
            "dominant_emotion": None
        }
    parsedRes = json.loads(res.text)
    output = parsedRes["emotionPredictions"][0]["emotion"]
    highest_score = 0
    dominant_emotion = ""
    for key, value in output.items():
        if value > highest_score:
            highest_score = value
            dominant_emotion = key
    output['dominant_emotion'] = dominant_emotion
    return output