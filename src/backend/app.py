import os
import json
import uuid
import datetime
from flask import Flask, request, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
import os
import json
import uuid
import datetime
from flask import Flask, request, jsonify, send_from_directory
import sys
try:
    import google.generativeai as genai
    GEMINI_PKG_AVAILABLE = True
except Exception:
    genai = None
    GEMINI_PKG_AVAILABLE = False
try:
    import requests
except Exception:
    requests = None
try:
    import openai
    OPENAI_PKG_AVAILABLE = True
except Exception:
    openai = None
    OPENAI_PKG_AVAILABLE = False

# Add the src directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Try to load environment variables if dotenv is available
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("python-dotenv not installed, skipping environment variable loading")

# --- Gemini API Configuration ---
# IMPORTANT: Replace "YOUR_GEMINI_API_KEY" with your actual Google AI Studio API key
# You can get a key from: https://aistudio.google.com/app/apikey
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_GEMINI_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

if GEMINI_API_KEY == "YOUR_GEMINI_API_KEY":
    print("Warning: GEMINI_API_KEY is not set. Gemini will be disabled unless configured.")
else:
    if GEMINI_PKG_AVAILABLE and genai is not None:
        try:
            genai.configure(api_key=GEMINI_API_KEY)
        except Exception as e:
            print("Could not configure Gemini client:", e)
    else:
        print("google.generativeai package not installed; Gemini integration disabled.")

if OPENAI_API_KEY:
    if OPENAI_PKG_AVAILABLE and openai is not None:
        try:
            openai.api_key = OPENAI_API_KEY
            print("OpenAI configured from OPENAI_API_KEY")
        except Exception as e:
            print("OpenAI package present but failed to configure:", e)
    else:
        print("OPENAI_API_KEY set but openai package not installed; OpenAI calls will not work until package is installed.")

# Initialize Flask app and point to the public directory for static files
app = Flask(__name__, static_folder=os.path.join('..', '..', 'public'), static_url_path='')

# Configure SQLite database (file stored in project data/)
db_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'data', 'fahmak.db')
db_uri = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_DATABASE_URI'] = db_uri
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# JWT Configuration
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'change-this-secret-in-production')
# Access token expiry (seconds) - default 1 day
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = int(os.environ.get('JWT_ACCESS_TOKEN_EXPIRES', 60 * 60 * 24))

# Initialize extensions
db = SQLAlchemy(app)
migrate = Migrate(app, db)
jwt = JWTManager(app)


# Models: User, Conversation, Message
class User(db.Model):
    id = db.Column(db.String, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=True)
    password_hash = db.Column(db.String(200), nullable=False)
    session_token = db.Column(db.String(200), unique=True, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)

    def to_dict(self):
        return {'id': self.id, 'username': self.username, 'email': self.email}


class Conversation(db.Model):
    id = db.Column(db.String, primary_key=True)
    title = db.Column(db.String(200), nullable=True)
    timestamp = db.Column(db.String, nullable=True)
    user_id = db.Column(db.String, db.ForeignKey('user.id'), nullable=True)
    provider = db.Column(db.String(80), nullable=True, default='openai')
    messages = db.relationship('Message', backref='conversation', cascade='all, delete-orphan', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title or 'Conversation',
            'timestamp': self.timestamp,
            'provider': self.provider,
            'messages': [m.to_dict() for m in self.messages]
        }


class Message(db.Model):
    id = db.Column(db.String, primary_key=True)
    conversation_id = db.Column(db.String, db.ForeignKey('conversation.id'), nullable=False)
    type = db.Column(db.String(20), nullable=False)  # 'user' or 'bot'
    content = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.String, nullable=False)

    def to_dict(self):
        return {'id': self.id, 'type': self.type, 'content': self.content, 'timestamp': self.timestamp}


# Ensure data directory exists and create DB tables
os.makedirs(os.path.dirname(db_path), exist_ok=True)
with app.app_context():
    try:
        db.create_all()
    except Exception as e:
        print('Error creating database tables:', e)

# In-memory conversation store for demo/testing.
# In production, replace with a persistent DB (SQLite/Postgres/etc.).
conversations_store = {}

def _now_iso():
    return datetime.datetime.utcnow().replace(microsecond=0).isoformat() + 'Z'

def _create_message(sender, content):
    return {
        'id': str(uuid.uuid4()),
        'type': 'user' if sender == 'user' else 'bot',
        'content': content,
        'timestamp': _now_iso()
    }

def _simulate_response(message):
    # Simple rule-based fallback used when Gemini isn't configured
    msg = message.lower()
    if 'stress' in msg or 'anxiety' in msg:
        return "Stress and anxiety are common experiences. Have you tried any short relaxation exercises?"
    if 'friend' in msg or 'relationship' in msg:
        return "Relationships can be complex. Would you like to tell me more about what happened?"
    if 'school' in msg or 'exam' in msg or 'study' in msg:
        return "School and exams can be overwhelming. What subject are you finding most difficult?"
    # generic
    return "I understand. Tell me more — I'm here to listen."

def _get_ai_response_from_gemini(prompt_text):
    # Use the SDK only if it was importable
    if not GEMINI_PKG_AVAILABLE or genai is None:
        return None
    try:
        model = genai.GenerativeModel('gemini-pro')
        # The SDK shape may vary; this is a simple usage pattern and may need adjustment per SDK version
        response = model.generate_content(prompt_text)
        # response may be an object with text attribute
        if hasattr(response, 'text'):
            return response.text
        # fallback: convert to string
        return str(response)
    except Exception as e:
        print('Gemini call failed:', e)
        return None

def _get_ai_response_from_openai(prompt_text):
    # Use OpenAI chat completions if openai package and key are available
    if not OPENAI_API_KEY:
        return None
    try:
        # Prefer the openai package if available
        if OPENAI_PKG_AVAILABLE and openai is not None:
            resp = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt_text}],
                max_tokens=512,
                temperature=0.7
            )
            if resp and 'choices' in resp and len(resp['choices']) > 0:
                return resp['choices'][0]['message']['content']
        # Fallback to raw HTTP call if requests available
        if requests is not None:
            headers = {
                'Authorization': f'Bearer {OPENAI_API_KEY}',
                'Content-Type': 'application/json'
            }
            payload = {
                'model': 'gpt-3.5-turbo',
                'messages': [{'role': 'user', 'content': prompt_text}],
                'max_tokens': 512,
                'temperature': 0.7
            }
            r = requests.post('https://api.openai.com/v1/chat/completions', headers=headers, json=payload, timeout=15)
            r.raise_for_status()
            j = r.json()
            if 'choices' in j and len(j['choices']) > 0:
                return j['choices'][0]['message']['content']
    except Exception as e:
        print('OpenAI call failed:', e)
    return None


HUGGINGFACE_API_KEY = os.environ.get('HUGGINGFACE_API_KEY')
HUGGINGFACE_MODEL = os.environ.get('HUGGINGFACE_MODEL', 'gpt2')

def _get_ai_response_from_huggingface(prompt_text):
    if not HUGGINGFACE_API_KEY or requests is None:
        return None
    try:
        url = f'https://api-inference.huggingface.co/models/{HUGGINGFACE_MODEL}'
        headers = {
            'Authorization': f'Bearer {HUGGINGFACE_API_KEY}',
            'Accept': 'application/json'
        }
        payload = { 'inputs': prompt_text }
        r = requests.post(url, headers=headers, json=payload, timeout=20)
        r.raise_for_status()
        j = r.json()
        if isinstance(j, list) and len(j) > 0:
            item = j[0]
            if isinstance(item, dict) and 'generated_text' in item:
                return item['generated_text']
            return str(item)
        if isinstance(j, dict):
            if 'generated_text' in j:
                return j['generated_text']
            if 'error' in j:
                return None
            return str(j)
        return None
    except Exception as e:
        print('Hugging Face call failed:', e)
        return None

# --- Chatbot API Endpoints ---

@app.route('/api/send', methods=['POST'])
def send_message():
    """Receives a message from the user, sends it to Gemini, and returns the response."""
    body = request.get_json() or {}
    if 'message' not in body:
        return jsonify({"error": "No message provided"}), 400

    user_message = body.get('message')
    conversation_id = body.get('conversation_id') or str(uuid.uuid4())
    provider = body.get('provider', None)

    # Persist conversation and messages to DB
    conv = Conversation.query.get(conversation_id)
    if not conv:
        # Determine provider default: prefer provided provider, else OpenAI if key present, else huggingface if key present, else gemini if configured, else mock
        default_provider = 'openai' if OPENAI_API_KEY else ('huggingface' if HUGGINGFACE_API_KEY else ('gemini' if GEMINI_API_KEY != 'YOUR_GEMINI_API_KEY' else 'mock'))
        conv = Conversation(id=conversation_id, title='New Conversation', timestamp=_now_iso(), provider=(provider or default_provider))
        db.session.add(conv)
        db.session.commit()

    # Create user message
    user_msg = Message(id=str(uuid.uuid4()), conversation_id=conv.id, type='user', content=user_message, timestamp=_now_iso())
    db.session.add(user_msg)
    conv.timestamp = _now_iso()
    db.session.commit()

    # associate user from JWT if provided
    try:
        # Try to get JWT identity without requiring authentication
        uid = get_jwt_identity()
        if uid:
            conv.user_id = uid
    except Exception:
        pass

    # Determine AI response via provider adapters
    ai_text = None
    use_provider = provider or conv.provider or 'mock'
    if use_provider == 'openai' and OPENAI_API_KEY:
        ai_text = _get_ai_response_from_openai(user_message)
    elif use_provider == 'huggingface' and HUGGINGFACE_API_KEY:
        ai_text = _get_ai_response_from_huggingface(user_message)
    elif use_provider == 'gemini' and GEMINI_API_KEY != "YOUR_GEMINI_API_KEY":
        ai_text = _get_ai_response_from_gemini(user_message)

    if not ai_text:
        ai_text = _simulate_response(user_message)

    bot_msg = Message(id=str(uuid.uuid4()), conversation_id=conv.id, type='bot', content=ai_text, timestamp=_now_iso())
    db.session.add(bot_msg)
    conv.timestamp = _now_iso()
    db.session.commit()

    return jsonify({'response': ai_text, 'conversation': conv.to_dict()})

@app.route('/api/history', methods=['GET'])
def get_history():
    """Returns conversation summaries from the DB."""
    # If user is authenticated, return only their conversations; else return all
    try:
        # Try to get JWT identity without requiring authentication
        uid = get_jwt_identity()
    except Exception:
        uid = None

    if uid:
        convs = Conversation.query.filter_by(user_id=uid).order_by(Conversation.timestamp.desc()).all()
    else:
        convs = Conversation.query.order_by(Conversation.timestamp.desc()).all()
    summaries = []
    for conv in convs:
        last_preview = ''
        if conv.messages:
            last_preview = conv.messages[-1].content[:100]
        summaries.append({'id': conv.id, 'title': conv.title or 'Conversation', 'timestamp': conv.timestamp, 'last_preview': last_preview})
    return jsonify({'conversations': summaries})

@app.route('/api/conversation/<conversation_id>', methods=['GET'])
def get_conversation(conversation_id):
    conv = Conversation.query.get(conversation_id)
    if not conv:
        return jsonify({'error': 'Conversation not found'}), 404
    return jsonify({'conversation': conv.to_dict()})


@app.route('/api/conversation/clear', methods=['POST'])
def clear_conversation():
    body = request.get_json() or {}
    conv_id = body.get('conversation_id')
    if not conv_id:
        return jsonify({'error': 'conversation_id required'}), 400
    conv = Conversation.query.get(conv_id)
    if not conv:
        return jsonify({'error': 'Conversation not found'}), 404
    # Authorization: if conversation is owned, ensure caller is same user (if JWT provided)
    try:
        # Try to get JWT identity without requiring authentication
        uid = get_jwt_identity()
    except Exception:
        uid = None
    if conv.user_id and uid and conv.user_id != uid:
        return jsonify({'error': 'Not authorized to delete messages in this conversation'}), 403
    # Authorization: if conversation is owned, ensure caller is same user (if JWT provided)
    try:
        # Try to get JWT identity without requiring authentication
        uid = get_jwt_identity()
    except Exception:
        uid = None
    if conv.user_id and uid and conv.user_id != uid:
        return jsonify({'error': 'Not authorized to clear this conversation'}), 403
    # delete messages
    Message.query.filter_by(conversation_id=conv_id).delete()
    conv.timestamp = _now_iso()
    db.session.commit()
    return jsonify({'ok': True, 'conversation': conv.to_dict()})


@app.route('/api/signup', methods=['POST'])
def signup():
    body = request.get_json() or {}
    username = body.get('username')
    password = body.get('password')
    email = body.get('email')
    if not username or not password:
        return jsonify({'error': 'username and password required'}), 400
    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'username already exists'}), 400
    uid = str(uuid.uuid4())
    password_hash = generate_password_hash(password)
    user = User(id=uid, username=username, email=email, password_hash=password_hash)
    db.session.add(user)
    db.session.commit()
    # Create JWT access token
    access_token = create_access_token(identity=uid, additional_claims={'username': username})
    return jsonify({'ok': True, 'user': user.to_dict(), 'access_token': access_token})


@app.route('/api/login', methods=['POST'])
def login():
    body = request.get_json() or {}
    username = body.get('username')
    password = body.get('password')
    if not username or not password:
        return jsonify({'error': 'username and password required'}), 400
    user = User.query.filter_by(username=username).first()
    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({'error': 'invalid credentials'}), 401
    # create JWT access token
    access_token = create_access_token(identity=user.id, additional_claims={'username': user.username})
    return jsonify({'ok': True, 'user': user.to_dict(), 'access_token': access_token})


@app.route('/api/user/profile', methods=['GET'])
@jwt_required()
def get_user_profile():
    """Get current user profile information."""
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify({'ok': True, 'user': user.to_dict()})


@app.route('/api/user/profile', methods=['PUT'])
@jwt_required()
def update_user_profile():
    """Update current user profile information."""
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    body = request.get_json() or {}
    email = body.get('email')
    
    if email is not None:
        user.email = email
    
    db.session.commit()
    return jsonify({'ok': True, 'user': user.to_dict()})


@app.route('/api/user/change-password', methods=['POST'])
@jwt_required()
def change_password():
    """Change user password."""
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    body = request.get_json() or {}
    current_password = body.get('current_password')
    new_password = body.get('new_password')
    
    if not current_password or not new_password:
        return jsonify({'error': 'Current password and new password required'}), 400
    
    if not check_password_hash(user.password_hash, current_password):
        return jsonify({'error': 'Current password is incorrect'}), 400
    
    if len(new_password) < 6:
        return jsonify({'error': 'New password must be at least 6 characters'}), 400
    
    user.password_hash = generate_password_hash(new_password)
    db.session.commit()
    return jsonify({'ok': True, 'message': 'Password changed successfully'})


@app.route('/api/message/delete', methods=['POST'])
def delete_message():
    """Delete a single message by id from a conversation."""
    body = request.get_json() or {}
    conv_id = body.get('conversation_id')
    message_id = body.get('message_id')
    if not conv_id or not message_id:
        return jsonify({'error': 'conversation_id and message_id required'}), 400
    conv = Conversation.query.get(conv_id)
    if not conv:
        return jsonify({'error': 'Conversation not found'}), 404
    msg = Message.query.get(message_id)
    if not msg:
        return jsonify({'error': 'Message not found'}), 404
    db.session.delete(msg)
    conv.timestamp = _now_iso()
    db.session.commit()
    return jsonify({'ok': True, 'conversation': conv.to_dict()})


@app.route('/api/seed', methods=['POST'])
def seed_data():
    """Seed database with a demo user and conversation if empty. Not protected for convenience in dev."""
    try:
        if User.query.first():
            return jsonify({'ok': True, 'msg': 'Already seeded'})
        demo_id = str(uuid.uuid4())
        demo_user = User(id=demo_id, username='demo', email='demo@example.com', password_hash=generate_password_hash('demo'))
        db.session.add(demo_user)
        # sample conversation
        conv = Conversation(id=str(uuid.uuid4()), title='Welcome', timestamp=_now_iso(), user_id=demo_id, provider='mock')
        db.session.add(conv)
        m1 = Message(id=str(uuid.uuid4()), conversation_id=conv.id, type='bot', content='Welcome to Fahmak — this is a seeded conversation.', timestamp=_now_iso())
        db.session.add(m1)
        db.session.commit()
        return jsonify({'ok': True})
    except Exception as e:
        print('Seeding failed:', e)
        return jsonify({'error': 'Seeding failed'}), 500


# --- Frontend Serving ---

@app.route('/')
def index():
    """Serves the main index.html file."""
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serves other static files."""
    return send_from_directory(app.static_folder, path)


@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok', 'time': _now_iso()}), 200


if __name__ == '__main__':
    print("Starting Fahmak Chatbot Backend...")
    print("Your app will be available at http://localhost:5000")
    # The host '0.0.0.0' makes the server accessible from your local network
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=False)