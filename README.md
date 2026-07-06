# 📚 Personal Learning Assistant

A powerful AI-powered learning companion that transforms your PDF documents into interactive study materials. Upload any PDF and get instant summaries, quizzes, concept explanations, study notes, and interactive Q&A sessions.

## 🌟 Features

### 📄 Document Processing
- **PDF Upload**: Easy drag-and-drop PDF upload
- **Text Extraction**: Advanced text extraction from PDFs using PyPDF2
- **Multi-page Support**: Handles documents of any length

### 🧠 AI-Powered Analysis
- **Smart Summarization**: Generate brief, medium, or detailed summaries
- **Auto Quiz Generation**: Create customizable quizzes with different difficulty levels
- **Concept Explanation**: Explain complex topics in multiple styles (Simple, Technical, Examples, Step-by-Step)
- **Study Notes Creation**: Generate structured notes in various formats (Outline, Bullet Points, Mind Map, Cornell Notes)
- **Interactive Q&A**: Ask any question about your document and get AI-powered answers

### 🎯 Customization Options
- **Summary Levels**: Brief, Medium, Detailed
- **Quiz Difficulty**: Easy, Medium, Hard (3-10 questions)
- **Explanation Styles**: Simple, Technical, Examples, Step-by-Step
- **Note Formats**: Outline, Bullet Points, Mind Map, Cornell Notes

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Gemini API key (free from Google AI Studio)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd personal-learning-assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key**
   - Get your free Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Copy `.env.example` to `.env`
   - Add your API key to the `.env` file:
     ```
     GEMINI_API_KEY=your_actual_api_key_here
     ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   - Navigate to `http://localhost:7860`
   - Start uploading and learning!

## 📖 How to Use

### Step 1: Upload Your Document
1. Go to the "📄 Document Upload" tab
2. Select your PDF file using the file picker
3. Click "Process Document" to extract text

### Step 2: Explore Features

#### 📝 Document Summary
- Choose your preferred detail level
- Get instant comprehensive summaries
- Perfect for quick understanding

#### 🧠 Quiz Generator  
- Select number of questions (3-10)
- Choose difficulty level
- Get multiple-choice questions with explanations

#### 💡 Concept Explainer
- Enter any concept from your document
- Choose explanation style
- Get tailored explanations

#### 📋 Study Notes
- Select your preferred note format
- Generate structured study materials
- Export-ready formats

#### ❓ Interactive Q&A
- Ask specific questions about the document
- Get detailed, context-aware answers
- Perfect for clarifying doubts

## 🛠 Tech Stack

- **Frontend**: Gradio (Python web framework)
- **AI Model**: Google Gemini Pro API
- **PDF Processing**: PyPDF2
- **Environment**: Python-dotenv
- **Deployment**: Local/Cloud ready

## 📁 Project Structure
