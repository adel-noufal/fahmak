# AI Mental Health Monitor

An AI-powered system designed to detect and monitor early signs of depression, anxiety, and stress through Natural Language Processing (NLP) and speech analysis.

## Project Overview

This application leverages artificial intelligence to identify subtle changes in a person's voice tone, speech patterns, and written text that may indicate deteriorating mental health. The system operates as a mobile or web-based application where users can record short daily voice notes and/or input text entries.

### Key Features

- **Text Analysis**: Analyzes sentiment, linguistic markers, and patterns in user-written entries
- **Speech Analysis**: Examines acoustic features (pitch, tone, speech rate) in voice recordings
- **Mental Health Scoring**: Generates a daily "mental health wellness score" based on AI analysis
- **Personalized Suggestions**: Provides tailored recommendations based on detected patterns
- **Privacy-Focused**: Implements strict privacy and data security protocols

## Technology Stack

### NLP and Text Analysis
- Hugging Face Transformers
- spaCy
- NLTK

### Speech Analysis
- librosa
- pyAudioAnalysis
- SoundFile

### Machine Learning
- TensorFlow/PyTorch
- LSTM Networks
- Transformer-based classifiers

### Deployment
- Streamlit (Web Interface)
- Flask (API Backend)
- TensorFlow Lite (Mobile)

## Project Structure

```
ai-mental-health-monitor/
├── src/
│   ├── frontend/           # User interface components
│   ├── backend/
│   │   ├── text_analysis/  # NLP and text processing modules
│   │   ├── speech_analysis/ # Voice analysis modules
│   │   └── models/         # ML model definitions and training
│   └── data/               # Data storage (non-sensitive)
├── requirements.txt        # Project dependencies
└── README.md              # Project documentation
```

## Setup Instructions

### Prerequisites
- Python 3.9+
- pip (Python package manager)
- Virtual environment tool (recommended)

### Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/ai-mental-health-monitor.git
   cd ai-mental-health-monitor
   ```

2. Create and activate a virtual environment:
   ```
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Download required models:
   ```
   python -m spacy download en_core_web_md
   ```

### Running the Application

1. Start the backend server:
   ```
   python src/backend/app.py
   ```

2. Launch the frontend interface:
   ```
   streamlit run src/frontend/app.py
   ```

## Privacy and Data Security

This application prioritizes user privacy and data security:

- All analysis is performed on-device when possible
- Data is encrypted during storage and transmission
- Users maintain full control over their data
- No personal data is shared with third parties

## Project Significance

This project combines artificial intelligence, psychology, and healthcare to provide an accessible, affordable, and non-invasive early warning system for mental health challenges. By enabling individuals to recognize warning signs before they escalate, the system can play a critical role in reducing untreated mental health conditions, particularly among adolescents and young adults.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Mental health professionals who provided domain expertise
- Open-source AI and ML libraries that made this project possible
- Research papers on computational psychology and mental health monitoring