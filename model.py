from transformers import pipeline
sentiment_pipeline = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

def analyze_sentiment(text: str):
    result = sentiment_pipeline(text)[0]
    return {"label": result['label'], "score": round(result['score'], 4)}

if __name__ == "__main__":
    sample_text = "I love using transformers for natural language processing!"
    print(analyze_sentiment(sample_text))

    
    