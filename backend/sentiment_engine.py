import logging
# We will import transformers inside the class to avoid startup lag if not used
import warnings
warnings.filterwarnings("ignore") # Suppress HF warnings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SentimentAnalyzer:
    def __init__(self):
        """
        Initialize the sentiment analyzer with a pre-trained Transformer model.
        Using 'distilbert' for a good balance of speed and accuracy.
        """
        logger.info("Loading Sentiment Analysis Model (this may take a moment)...")
        try:
            from transformers import pipeline
            # force_download=False means it uses cached model if available
            self.analyzer = pipeline(
                "sentiment-analysis", 
                model="distilbert-base-uncased-finetuned-sst-2-english"
                # device=-1 for CPU (default)
            )
            logger.info("Model loaded successfully!")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            logger.error("Please ensure 'transformers' and 'torch' are installed: pip install transformers torch")
            self.analyzer = None

    def get_sentiment_score(self, text: str) -> float:
        """
        Analyzes the text and returns a float score between 0.0 (Negative) and 1.0 (Positive).
        """
        if not self.analyzer or not text:
            # Fallback if model fails or text is empty
            return 0.5 
            
        try:
            # The pipeline returns a list of dicts: [{'label': 'POSITIVE', 'score': 0.99}]
            result = self.analyzer(text)[0]
            
            score = result['score']
            label = result['label']
            
            # Normalize to 0-1 scale where 1 is absolute positive
            if label == 'NEGATIVE':
                # If model is 90% sure it's negative, score should be 0.1
                # If model is 60% sure it's negative, score should be 0.4
                return 1.0 - score
            else:
                # If model is 90% sure it's positive, score is 0.9
                return score
                
        except Exception as e:
            logger.warning(f"Error analyzing text '{text}': {e}")
            return 0.5

# Simple test input
if __name__ == "__main__":
    ai = SentimentAnalyzer()
    print(f"Test Score: {ai.get_sentiment_score('I love this product')}")
