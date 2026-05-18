import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from nltk.tokenize import word_tokenize, sent_tokenize
import re
import os

# Download necessary NLTK data
try:
    nltk.data.find('vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

try:
    nltk.data.find('punkt')
except LookupError:
    nltk.download('punkt')

class TextAnalyzer:
    """Class for analyzing text inputs for mental health indicators"""
    
    def __init__(self):
        # Initialize NLTK sentiment analyzer
        self.sentiment_analyzer = SentimentIntensityAnalyzer()
        
        # Define linguistic markers for mental health concerns
        self.depression_markers = [
            r"\b(sad|depressed|hopeless|worthless|tired|exhausted|empty)\b",
            r"\b(no(\s+)point|no(\s+)purpose|meaningless)\b",
            r"\b(can't(\s+)sleep|sleeping(\s+)too(\s+)much|insomnia)\b",
            r"\b(don't(\s+)enjoy|lost(\s+)interest|nothing(\s+)matters)\b"
        ]
        
        self.anxiety_markers = [
            r"\b(anxious|nervous|worried|scared|afraid|panic|stress)\b",
            r"\b(heart(\s+)racing|sweating|trembling|shaking)\b",
            r"\b(what(\s+)if|overthinking|obsessing|can't(\s+)focus)\b",
            r"\b(overwhelmed|too(\s+)much|can't(\s+)handle)\b"
        ]
        
        self.stress_markers = [
            r"\b(pressure|deadline|overworked|burnout|exhausted)\b",
            r"\b(too(\s+)many|overwhelming|burden|responsibility)\b",
            r"\b(no(\s+)time|busy|hectic|chaotic)\b",
            r"\b(tension|irritable|frustrated|angry)\b"
        ]
    
    def analyze(self, text):
        """Analyze text for mental health indicators"""
        # Process text with NLTK
        words = word_tokenize(text)
        sentences = sent_tokenize(text)
        
        # Get basic text metrics
        word_count = len(words)
        sentence_count = len(sentences)
        avg_word_length = sum(len(word) for word in words) / word_count if word_count > 0 else 0
        
        # Get NLTK sentiment scores
        sentiment_scores = self.sentiment_analyzer.polarity_scores(text)
        
        # Simplified emotion classification based on sentiment
        compound_score = sentiment_scores['compound']
        if compound_score >= 0.05:
            primary_emotion = "positive"
        elif compound_score <= -0.05:
            primary_emotion = "negative"
        else:
            primary_emotion = "neutral"
        
        emotions = [{"label": primary_emotion, "score": abs(compound_score)}]
        
        # Check for linguistic markers
        depression_count = sum(len(re.findall(pattern, text.lower())) for pattern in self.depression_markers)
        anxiety_count = sum(len(re.findall(pattern, text.lower())) for pattern in self.anxiety_markers)
        stress_count = sum(len(re.findall(pattern, text.lower())) for pattern in self.stress_markers)
        
        # Calculate linguistic diversity (unique words / total words)
        unique_words = set(word.lower() for word in words)
        linguistic_diversity = len(unique_words) / word_count if word_count > 0 else 0
        
        # Extract key phrases (simplified - just bigrams and trigrams)
        key_phrases = []
        for i in range(len(words) - 1):
            key_phrases.append(words[i] + " " + words[i+1])
        
        # Analyze pronoun usage (high self-reference can indicate mental health issues)
        first_person_pronouns = len([word for word in words if word.lower() in ['i', 'me', 'my', 'mine', 'myself']])
        first_person_ratio = first_person_pronouns / word_count if word_count > 0 else 0
        
        # Return comprehensive analysis results
        return {
            "metrics": {
                "word_count": word_count,
                "sentence_count": sentence_count,
                "avg_word_length": avg_word_length,
                "linguistic_diversity": linguistic_diversity,
                "first_person_ratio": first_person_ratio
            },
            "sentiment": {
                "compound": sentiment_scores["compound"],
                "positive": sentiment_scores["pos"],
                "neutral": sentiment_scores["neu"],
                "negative": sentiment_scores["neg"]
            },
            "emotion": emotions[0],
            "markers": {
                "depression": depression_count,
                "anxiety": anxiety_count,
                "stress": stress_count
            },
            "key_phrases": key_phrases[:10]  # Limit to top 10 phrases
        }