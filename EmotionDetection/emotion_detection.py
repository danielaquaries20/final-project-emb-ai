import requests

def emotion_detector(text_to_analyse):
    # Mendefinisikan URL endpoint untuk Watson NLP EmotionPredict
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    
    # Mendefinisikan headers spesifik yang diminta oleh layanan Watson
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    
    # Menyusun format data payload (body) sesuai standar API
    myobj = { "raw_document": { "text": text_to_analyse } }
    
    # Mengirimkan HTTP POST request ke Watson API
    response = requests.post(url, json=myobj, headers=headers)
    
    # Mengembalikan teks respons mentah dari API untuk Task 2
    return response.text