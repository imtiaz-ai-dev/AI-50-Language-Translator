# 🌐 AI Translator App

**50-Language Translator powered by AI** - Lightning-fast translations with advanced features

## 👨💻 Developed by Imtiaz
*Full Stack Developer | AI Enthusiast*

---

## ✨ Features

- 🌍 **50 Languages Support** - Translate between 50 different languages
- 🤖 **AI-Powered** - Uses Groq Llama 3.3 70B for accurate translations
- 🔍 **Auto Language Detection** - Automatically detects source language
- 📊 **Batch Translation** - Translate to multiple languages at once
- 📜 **Translation History** - Keep track of your translations
- 📁 **File Upload** - Support for PDF and text files
- ⚙️ **Quality Settings** - Choose between Fast, Balanced, and Accurate modes
- 💾 **Download Results** - Save translations as text files

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Groq API Key (free from [console.groq.com](https://console.groq.com))

### Installation

1. **Clone or download this project**
```bash
git clone <repository-url>
cd "Build Translater App"
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up API Key**
   - Get free API key from [console.groq.com](https://console.groq.com)
   - Create `.env` file in project root:
```env
GROQ_API_KEY=your_api_key_here
```

4. **Run the app**
```bash
streamlit run app.py
```

## 🎯 How to Use

### Basic Translation
1. Enter your Groq API key in the sidebar
2. Select source and target languages
3. Type or paste text to translate
4. Click "🚀 Translate"

### File Upload
1. Upload PDF or text file
2. Click "🔍 Extract Text from File"
3. Translate the extracted text

### Batch Translation
1. Go to "📊 Batch Mode" tab
2. Enter text and select multiple target languages
3. Click "🚀 Translate to All"

## 🌍 Supported Languages

English, Urdu, Arabic, Hindi, Punjabi, Sindhi, Pashto, Persian, Turkish, Chinese (Simplified), Chinese (Traditional), Japanese, Korean, French, German, Spanish, Italian, Russian, Portuguese, Indonesian, Bengali, Vietnamese, Thai, Dutch, Polish, Ukrainian, Romanian, Greek, Czech, Swedish, Hungarian, Hebrew, Danish, Finnish, Norwegian, Slovak, Bulgarian, Croatian, Serbian, Malay, Tamil, Telugu, Marathi, Gujarati, Kannada, Swahili, Amharic, Nepali, Sinhala, Burmese

## ⚙️ Configuration

### Quality Settings
- **Fast** (0.1) - Quick translations
- **Balanced** (0.2) - Good balance of speed and quality
- **Accurate** (0.3) - Most accurate translations

### File Support
- **PDF** - Extracts text using PyPDF2
- **Text files** - Direct text processing
- **Images/Videos** - Currently unavailable (Groq deprecated vision models)

## 🔧 Technical Details

### Dependencies
```
streamlit - Web interface
groq - AI translation API
python-dotenv - Environment variables
langdetect - Language detection
PyPDF2 - PDF text extraction
Pillow - Image processing
opencv-python - Computer vision
numpy - Numerical operations
```

### Architecture
- **Frontend**: Streamlit web interface
- **Backend**: Groq Llama 3.3 70B model
- **Language Detection**: langdetect library
- **File Processing**: PyPDF2 for PDFs

## 🛠️ Troubleshooting

### Common Issues

1. **API Key Error**
   - Make sure you have a valid Groq API key
   - Check if the key is correctly set in sidebar or .env file

2. **File Upload Issues**
   - Ensure file is PDF or text format
   - Check file size (large files may take time)

3. **Translation Errors**
   - Verify internet connection
   - Check if target language is supported
   - Try reducing text length

### Error Messages
- `GROQ_API_KEY not set` - Add your API key
- `No text found in PDF` - PDF might be image-based
- `Install PyPDF2` - Run `pip install PyPDF2`

## 📝 Usage Examples

### Basic Translation
```python
# Input: "Hello, how are you?"
# Source: English
# Target: Urdu
# Output: "ہیلو، آپ کیسے ہیں؟"
```

### Batch Translation
```python
# Input: "Welcome to our app"
# Targets: [Urdu, Arabic, Hindi]
# Outputs: 
# Urdu: "ہمارے ایپ میں خوش آمدید"
# Arabic: "مرحباً بكم في تطبيقنا"
# Hindi: "हमारे ऐप में आपका स्वागत है"
```

## 🔒 Privacy & Security

- API keys are stored securely
- No translation data is permanently stored
- All processing happens in real-time
- History is session-based only

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make your changes
4. Test thoroughly
5. Submit pull request

## 📄 License

This project is open source. Feel free to use and modify.

## 📞 Contact

**Imtiaz** - Full Stack Developer
- 🚀 Building innovative solutions with AI
- 💡 Passionate about technology and development

---

## 🎉 Acknowledgments

- **Groq** for providing fast AI inference
- **Streamlit** for the amazing web framework
- **Meta** for the Llama model
- **Community** for language detection libraries

---

*Made with ❤️ by Imtiaz*