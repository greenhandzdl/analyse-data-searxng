from transformers import pipeline
import torch


def initialize_sentiment_analyzer():
    """
    Initialize the sentiment analysis pipeline with a Chinese-friendly model
    """
    # Using a pre-trained Chinese sentiment analysis model
    # Try to use a Chinese-specific model first
    try:
        # Using bert-base-chinese with a fine-tuned sentiment model
        analyzer = pipeline(
            "sentiment-analysis",
            model="uer/roberta-base-finetuned-dianping-chinese",
            tokenizer="uer/roberta-base-finetuned-dianping-chinese"
        )
        print("Using Chinese-specific sentiment analysis model: uer/roberta-base-finetuned-dianping-chinese")
    except:
        try:
            # Fallback to another Chinese-friendly model
            analyzer = pipeline(
                "sentiment-analysis",
                model="siebert/sentiment-roberta-large-english",
                tokenizer="siebert/sentiment-roberta-large-english"
            )
            print("Using English-based sentiment analysis model (may work for basic Chinese): siebert/sentiment-roberta-large-english")
        except:
            # Ultimate fallback to a general model
            analyzer = pipeline("sentiment-analysis")
            print("Using default sentiment analysis model")
    
    return analyzer


def analyze_sentiment(text, analyzer):
    """
    Analyze the sentiment of a single text
    Returns a value between 0 and 1, where 0 is negative, 1 is positive
    """
    if not text or not text.strip():
        return 0.5  # Neutral for empty text
    
    result = analyzer(text)[0]
    
    # Different models return different formats, handling common cases
    label = result['label']
    score = result['score']
    
    # Convert model output to 0-1 scale
    # For models with labels like 'POSITIVE'/'NEGATIVE' or equivalents in Chinese models
    if 'POS' in label.upper() or 'positive' in label.lower() or 'POSITIVE' == label:
        # Convert confidence score to 0.5-1.0 range for positive
        sentiment = 0.5 + (score / 2.0)
    elif 'NEG' in label.upper() or 'negative' in label.lower() or 'NEGATIVE' == label:
        # Convert confidence score to 0.0-0.5 range for negative
        sentiment = 0.5 - (score / 2.0)
    else:
        # For neutral or other labels, return neutral value
        sentiment = 0.5
    
    # Ensure value is within 0-1 range
    sentiment = max(0.0, min(1.0, sentiment))
    
    return sentiment


def batch_analyze_sentiment(texts, analyzer):
    """
    Analyze sentiment for a batch of texts
    """
    results = []
    for text in texts:
        sentiment = analyze_sentiment(text, analyzer)
        results.append(sentiment)
    
    return results