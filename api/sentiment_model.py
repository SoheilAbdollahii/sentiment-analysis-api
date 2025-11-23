from transformers import pipeline

# بارگذاری مدل آماده از HuggingFace
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

def predict_sentiment(text: str):
    result = sentiment_pipeline(text)[0]
    return {
        "sentiment": result['label'].lower(),
        "confidence": round(result['score'], 2)
    }
