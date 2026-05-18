import numpy as np

class MentalHealthScorer:
    """Class for generating mental health wellness scores based on analysis results"""
    
    def __init__(self):
        # Define weights for different factors in scoring
        # These weights would ideally be tuned based on clinical data
        self.text_weights = {
            "sentiment": 0.35,  # Sentiment analysis has strong correlation
            "emotion": 0.25,   # Emotion classification
            "markers": 0.30,   # Linguistic markers for specific conditions
            "metrics": 0.10    # Text metrics (word count, diversity, etc.)
        }
        
        self.speech_weights = {
            "pitch": 0.20,       # Pitch characteristics
            "energy": 0.20,      # Energy/volume characteristics
            "speech_rate": 0.15, # Speed of speech
            "voice_quality": 0.15, # Jitter, shimmer
            "silence": 0.15,    # Pauses, silence ratio
            "spectral": 0.15    # Spectral features
        }
        
        # Define score ranges (0-100 scale)
        self.score_ranges = {
            "excellent": (80, 100),
            "good": (65, 80),
            "moderate": (50, 65),
            "concerning": (35, 50),
            "poor": (0, 35)
        }
    
    def score_text_analysis(self, analysis_results):
        """Generate a mental health score based on text analysis results"""
        if not analysis_results or "error" in analysis_results:
            return {
                "score": 50,  # Neutral score when analysis fails
                "category": "moderate",
                "confidence": 0.0,
                "factors": {}
            }
        
        # Calculate sentiment factor (0-100)
        # Convert compound sentiment from [-1, 1] to [0, 100]
        sentiment_score = (analysis_results["sentiment"]["compound"] + 1) * 50
        
        # Calculate emotion factor (0-100)
        # This is simplified; in production would map emotions to scores
        emotion_label = analysis_results["emotion"]["label"]
        emotion_score = 0
        if emotion_label in ["joy", "love", "surprise"]:
            emotion_score = 80  # Positive emotions
        elif emotion_label in ["neutral"]:
            emotion_score = 60  # Neutral emotions
        elif emotion_label in ["sadness", "fear"]:
            emotion_score = 30  # Concerning emotions
        elif emotion_label in ["anger", "disgust"]:
            emotion_score = 20  # Very concerning emotions
        
        # Calculate markers factor (0-100)
        # Higher counts of markers indicate lower scores
        depression_count = analysis_results["markers"]["depression"]
        anxiety_count = analysis_results["markers"]["anxiety"]
        stress_count = analysis_results["markers"]["stress"]
        
        # Scale marker counts (more markers = lower score)
        total_markers = depression_count + anxiety_count + stress_count
        markers_score = max(0, 100 - (total_markers * 10))
        
        # Calculate metrics factor (0-100)
        metrics = analysis_results["metrics"]
        
        # Linguistic diversity (higher is better)
        diversity_score = min(100, metrics["linguistic_diversity"] * 200)
        
        # First person pronoun ratio (higher might indicate self-focus)
        # Moderate use is normal, excessive use might indicate issues
        fp_ratio = metrics["first_person_ratio"]
        fp_score = 100 if fp_ratio < 0.05 else \
                  80 if fp_ratio < 0.10 else \
                  60 if fp_ratio < 0.15 else \
                  40 if fp_ratio < 0.20 else 20
        
        # Combine metrics scores
        metrics_score = (diversity_score * 0.7) + (fp_score * 0.3)
        
        # Calculate weighted total score
        factors = {
            "sentiment": sentiment_score,
            "emotion": emotion_score,
            "markers": markers_score,
            "metrics": metrics_score
        }
        
        total_score = sum(score * self.text_weights[factor] for factor, score in factors.items())
        
        # Determine score category
        category = self._get_score_category(total_score)
        
        # Calculate confidence based on amount of text
        # More text generally means more reliable analysis
        word_count = metrics["word_count"]
        confidence = min(1.0, word_count / 100)  # Max confidence at 100+ words
        
        return {
            "score": round(total_score, 1),
            "category": category,
            "confidence": round(confidence, 2),
            "factors": {k: round(v, 1) for k, v in factors.items()}
        }
    
    def score_speech_analysis(self, analysis_results):
        """Generate a mental health score based on speech analysis results"""
        if not analysis_results or "error" in analysis_results:
            return {
                "score": 50,  # Neutral score when analysis fails
                "category": "moderate",
                "confidence": 0.0,
                "factors": {}
            }
        
        # Calculate pitch factor (0-100)
        pitch_data = analysis_results["pitch"]
        
        # Low or high pitch can indicate issues
        avg_pitch = pitch_data["average"]
        pitch_std = pitch_data["std_dev"]
        
        # Score based on pitch average and variation
        if 100 <= avg_pitch <= 250:  # Healthy pitch range
            pitch_avg_score = 80
        elif avg_pitch < 80 or avg_pitch > 300:  # Concerning ranges
            pitch_avg_score = 30
        else:  # Borderline ranges
            pitch_avg_score = 60
        
        # Some variation is healthy, too little or too much can indicate issues
        if 10 <= pitch_std <= 50:  # Healthy variation
            pitch_var_score = 80
        elif pitch_std < 5 or pitch_std > 80:  # Concerning variation
            pitch_var_score = 30
        else:  # Borderline variation
            pitch_var_score = 60
        
        pitch_score = (pitch_avg_score * 0.6) + (pitch_var_score * 0.4)
        
        # Calculate energy factor (0-100)
        energy_data = analysis_results["energy"]
        avg_energy = energy_data["average"]
        energy_std = energy_data["std_dev"]
        
        # Score based on energy level and variation
        if avg_energy < 0.01:  # Very low energy
            energy_avg_score = 20
        elif avg_energy < 0.05:  # Low energy
            energy_avg_score = 40
        elif avg_energy > 0.5:  # Very high energy
            energy_avg_score = 50
        else:  # Moderate energy
            energy_avg_score = 80
        
        # Some variation is healthy
        if energy_std < 0.005:  # Very little variation
            energy_var_score = 30
        elif energy_std > 0.2:  # Excessive variation
            energy_var_score = 50
        else:  # Moderate variation
            energy_var_score = 80
        
        energy_score = (energy_avg_score * 0.6) + (energy_var_score * 0.4)
        
        # Calculate speech rate factor (0-100)
        speech_rate = analysis_results["speech_rate"]
        
        if speech_rate < 2.0:  # Very slow
            speech_rate_score = 30
        elif speech_rate > 6.0:  # Very fast
            speech_rate_score = 40
        elif 3.0 <= speech_rate <= 5.0:  # Optimal range
            speech_rate_score = 90
        else:  # Borderline
            speech_rate_score = 70
        
        # Calculate voice quality factor (0-100)
        voice_quality = analysis_results["voice_quality"]
        jitter = voice_quality["jitter"]
        shimmer = voice_quality["shimmer"]
        
        # Jitter score (lower is better, but some variation is normal)
        if jitter < 0.01:  # Very stable
            jitter_score = 90
        elif jitter < 0.03:  # Normal
            jitter_score = 80
        elif jitter < 0.05:  # Slightly elevated
            jitter_score = 60
        else:  # High
            jitter_score = 30
        
        # Shimmer score (lower is better, but some variation is normal)
        if shimmer < 0.04:  # Very stable
            shimmer_score = 90
        elif shimmer < 0.07:  # Normal
            shimmer_score = 80
        elif shimmer < 0.12:  # Slightly elevated
            shimmer_score = 60
        else:  # High
            shimmer_score = 30
        
        voice_quality_score = (jitter_score * 0.5) + (shimmer_score * 0.5)
        
        # Calculate silence factor (0-100)
        silence_data = analysis_results["silence"]
        silence_ratio = silence_data["ratio"]
        
        # Too many or too few pauses can indicate issues
        if 0.2 <= silence_ratio <= 0.4:  # Healthy range
            silence_score = 90
        elif silence_ratio < 0.1:  # Very few pauses
            silence_score = 40
        elif silence_ratio > 0.5:  # Many pauses
            silence_score = 30
        else:  # Borderline
            silence_score = 60
        
        # Calculate spectral factor (0-100)
        # This is simplified; in production would use more sophisticated analysis
        spectral_data = analysis_results["spectral"]
        spectral_score = 70  # Default moderate score
        
        # Calculate weighted total score
        factors = {
            "pitch": pitch_score,
            "energy": energy_score,
            "speech_rate": speech_rate_score,
            "voice_quality": voice_quality_score,
            "silence": silence_score,
            "spectral": spectral_score
        }
        
        total_score = sum(score * self.speech_weights[factor] for factor, score in factors.items())
        
        # Incorporate direct indicators from analysis
        indicators = analysis_results["indicators"]
        depression_score = indicators["depression_score"]
        anxiety_score = indicators["anxiety_score"]
        
        # Adjust score based on direct indicators
        # Higher indicator scores mean more concerning patterns
        indicator_adjustment = -15 * (depression_score + anxiety_score)
        adjusted_score = max(0, min(100, total_score + indicator_adjustment))
        
        # Determine score category
        category = self._get_score_category(adjusted_score)
        
        # Calculate confidence based on audio duration
        # Longer recordings generally mean more reliable analysis
        duration = analysis_results["duration"]
        confidence = min(1.0, duration / 30)  # Max confidence at 30+ seconds
        
        return {
            "score": round(adjusted_score, 1),
            "category": category,
            "confidence": round(confidence, 2),
            "factors": {k: round(v, 1) for k, v in factors.items()},
            "indicators": {
                "depression": round(depression_score, 2),
                "anxiety": round(anxiety_score, 2)
            }
        }
    
    def _get_score_category(self, score):
        """Determine the category based on the score"""
        for category, (min_score, max_score) in self.score_ranges.items():
            if min_score <= score < max_score:
                return category
        return "moderate"  # Default fallback