# 🤖 Jarvis AI Assistant

A voice-enabled AI assistant built using Flask and OpenAI API. Jarvis can listen to voice commands, process them using AI, and respond with natural-sounding speech.

## ✨ Features

- 🎤 Voice Input (Speech Recognition)
- 🧠 OpenAI-powered Conversations
- 🔊 Text-to-Speech Responses
- 🌐 Flask Web Interface
- 💬 Real-time AI Interaction
- ⚡ Fast and Simple UI

## 🛠️ Tech Stack

- Python
- Flask
- OpenAI API
- SpeechRecognition
- Pyttsx3 / gTTS
- HTML
- CSS
- JavaScript

## 📂 Project Structure

```bash
Jarvis/
│
├── app.py
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   ├── js/
│   └── screenshots/
├── requirements.txt
└── README.md
```

## 🚀 Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/jarvis-ai-assistant.git
cd jarvis-ai-assistant
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Add OpenAI API Key

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

### 4. Run Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 📸 Screenshots

<img width="1710" height="1112" alt="Screenshot 2026-06-19 at 1 46 31 PM" src="https://github.com/user-attachments/assets/78fa07ea-8978-429b-8cc6-389a5a06db60" />


## 🎯 How It Works

1. User gives a voice command.
2. Speech is converted to text.
3. Text is sent to OpenAI API.
4. AI generates a response.
5. Response is converted to speech.
6. Jarvis speaks back to the user.

## 🔮 Future Improvements

- Memory Support
- File Handling
- WhatsApp Integration
- Weather Updates
- System Automation
- Multi-language Support

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch
3. Commit changes
4. Open a Pull Request

## 📜 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**Vansh Tanwar**

Made with ❤️ using Flask and OpenAI.
