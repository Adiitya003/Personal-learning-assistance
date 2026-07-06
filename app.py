import gradio as gr
from google import genai
import PyPDF2
import io
import os
from dotenv import load_dotenv
import json
import re
from typing import List, Dict, Any

# Load environment variables
load_dotenv()

class PersonalLearningAssistant:
    def __init__(self):
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("Please set GEMINI_API_KEY in your .env file")

        self.client = genai.Client(api_key=api_key)
        
        self.model_name = 'gemini-2.5-flash'  
        self.document_content = ""
        self.document_name = ""
        
    def extract_text_from_pdf(self, pdf_file) -> str:
        """Extract text content from uploaded PDF file"""
        try:
            if pdf_file is None:
                return "No file uploaded"
            
            # Read the PDF file
            pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file))
            text_content = ""
            
            # Extract text from all pages
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                text_content += page.extract_text() + "\n"
            
            self.document_content = text_content
            self.document_name = getattr(pdf_file, 'name', 'Uploaded Document')
            
            return f"✅ Successfully extracted text from PDF ({len(pdf_reader.pages)} pages)\n\nPreview:\n{text_content[:500]}..."
            
        except Exception as e:
            return f"❌ Error processing PDF: {str(e)}"
    
    def generate_summary(self, detail_level: str = "Medium") -> str:
        """Generate document summary using Gemini API"""
        if not self.document_content:
            return "Please upload a document first!"
        
        try:
            detail_prompts = {
                "Brief": "Provide a very concise summary in 2-3 sentences",
                "Medium": "Provide a comprehensive summary with key points and main ideas",
                "Detailed": "Provide a detailed summary with all important concepts, examples, and conclusions"
            }
            
            prompt = f"""
            {detail_prompts[detail_level]} of the following document:
            
            Document Content:
            {self.document_content}
            
            Please structure your summary with:
            1. Main Topic/Theme
            2. Key Points
            3. Important Details (if applicable)
            4. Conclusions/Takeaways
            """
            
            response = self.model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            return f"Error generating summary: {str(e)}"
    
    def generate_quiz(self, num_questions: int = 5, difficulty: str = "Medium") -> str:
        """Generate quiz questions from the document"""
        if not self.document_content:
            return "Please upload a document first!"
        
        try:
            difficulty_prompts = {
                "Easy": "basic recall and understanding questions",
                "Medium": "application and analysis questions", 
                "Hard": "synthesis and evaluation questions requiring deep understanding"
            }
            
            prompt = f"""
            Create {num_questions} {difficulty_prompts[difficulty]} based on this document:
            
            {self.document_content}
            
            Format each question as:
            Q[number]: [Question]
            A) [Option 1]
            B) [Option 2] 
            C) [Option 3]
            D) [Option 4]
            Correct Answer: [Letter]
            Explanation: [Brief explanation]
            
            Make sure questions test understanding of key concepts from the document.
            """
            
            response = self.model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            return f"Error generating quiz: {str(e)}"
    
    def explain_concept(self, concept: str, explanation_style: str = "Simple") -> str:
        """Explain complex concepts in different styles"""
        if not self.document_content:
            return "Please upload a document first!"
        
        try:
            style_prompts = {
                "Simple": "Explain like I'm 10 years old, using simple words and analogies",
                "Technical": "Provide a technical explanation with proper terminology",
                "Examples": "Focus on practical examples and real-world applications",
                "Step-by-Step": "Break down into clear, sequential steps"
            }
            
            prompt = f"""
            Based on this document content:
            {self.document_content}
            
            {style_prompts[explanation_style]} the concept: "{concept}"
            
            If the concept is not directly mentioned in the document, try to relate it to similar concepts that are discussed.
            """
            
            response = self.model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            return f"Error explaining concept: {str(e)}"
    
    def create_study_notes(self, note_style: str = "Outline") -> str:
        """Create structured study notes"""
        if not self.document_content:
            return "Please upload a document first!"
        
        try:
            style_prompts = {
                "Outline": "Create a hierarchical outline with main topics, subtopics, and key points",
                "Bullet Points": "Create concise bullet points covering all important information",
                "Mind Map": "Create a text-based mind map structure showing relationships between concepts",
                "Cornell Notes": "Create Cornell-style notes with cues, notes, and summary sections"
            }
            
            prompt = f"""
            Create {note_style.lower()} study notes from this document:
            
            {self.document_content}
            
            {style_prompts[note_style]}
            
            Focus on:
            - Key concepts and definitions
            - Important facts and figures
            - Relationships between ideas
            - Examples and applications
            """
            
            response = self.model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            return f"Error creating study notes: {str(e)}"
    
    def interactive_qa(self, question: str) -> str:
        """Answer questions about the document interactively"""
        if not self.document_content:
            return "Please upload a document first!"
        
        try:
            prompt = f"""
            Based on this document:
            {self.document_content}
            
            Question: {question}
            
            Please provide a comprehensive answer based on the document content. If the answer is not directly in the document, mention that and provide the best related information available.
            """
            
            response = self.model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            return f"Error answering question: {str(e)}"

# Initialize the learning assistant
learning_assistant = PersonalLearningAssistant()

# Create Gradio interface
def create_interface():
    with gr.Blocks(title="Personal Learning Assistant", theme=gr.themes.Soft()) as demo:
        gr.Markdown("""
        # 📚 Personal Learning Assistant
        
        Upload PDFs and create an interactive learning companion that generates summaries, quizzes, explanations, and more!
        
        ## 🚀 Features:
        - **Document Summarization**: Get key insights quickly
        - **Auto Quiz Generation**: Test your understanding  
        - **Concept Explanation**: Understand complex topics
        - **Study Notes**: Create structured notes
        - **Interactive Q&A**: Ask questions about your document
        """)
        
        with gr.Tab("📄 Document Upload"):
            with gr.Row():
                with gr.Column():
                    pdf_upload = gr.File(
                        label="Upload PDF Document",
                        file_types=[".pdf"],
                        type="binary"
                    )
                    upload_btn = gr.Button("Process Document", variant="primary")
                
                with gr.Column():
                    upload_output = gr.Textbox(
                        label="Processing Status",
                        lines=10,
                        interactive=False
                    )
            
            upload_btn.click(
                learning_assistant.extract_text_from_pdf,
                inputs=[pdf_upload],
                outputs=[upload_output]
            )
        
        with gr.Tab("📝 Document Summary"):
            with gr.Row():
                with gr.Column():
                    detail_level = gr.Radio(
                        choices=["Brief", "Medium", "Detailed"],
                        value="Medium",
                        label="Summary Detail Level"
                    )
                    summary_btn = gr.Button("Generate Summary", variant="primary")
                
                with gr.Column():
                    summary_output = gr.Textbox(
                        label="Document Summary",
                        lines=15,
                        interactive=False
                    )
            
            summary_btn.click(
                learning_assistant.generate_summary,
                inputs=[detail_level],
                outputs=[summary_output]
            )
        
        with gr.Tab("🧠 Quiz Generator"):
            with gr.Row():
                with gr.Column():
                    num_questions = gr.Slider(
                        minimum=3,
                        maximum=10,
                        value=5,
                        step=1,
                        label="Number of Questions"
                    )
                    difficulty = gr.Radio(
                        choices=["Easy", "Medium", "Hard"],
                        value="Medium",
                        label="Difficulty Level"
                    )
                    quiz_btn = gr.Button("Generate Quiz", variant="primary")
                
                with gr.Column():
                    quiz_output = gr.Textbox(
                        label="Generated Quiz",
                        lines=20,
                        interactive=False
                    )
            
            quiz_btn.click(
                learning_assistant.generate_quiz,
                inputs=[num_questions, difficulty],
                outputs=[quiz_output]
            )
        
        with gr.Tab("💡 Concept Explainer"):
            with gr.Row():
                with gr.Column():
                    concept_input = gr.Textbox(
                        label="Enter Concept to Explain",
                        placeholder="e.g., machine learning, photosynthesis, etc."
                    )
                    explanation_style = gr.Radio(
                        choices=["Simple", "Technical", "Examples", "Step-by-Step"],
                        value="Simple",
                        label="Explanation Style"
                    )
                    explain_btn = gr.Button("Explain Concept", variant="primary")
                
                with gr.Column():
                    explanation_output = gr.Textbox(
                        label="Concept Explanation",
                        lines=15,
                        interactive=False
                    )
            
            explain_btn.click(
                learning_assistant.explain_concept,
                inputs=[concept_input, explanation_style],
                outputs=[explanation_output]
            )
        
        with gr.Tab("📋 Study Notes"):
            with gr.Row():
                with gr.Column():
                    note_style = gr.Radio(
                        choices=["Outline", "Bullet Points", "Mind Map", "Cornell Notes"],
                        value="Outline",
                        label="Note Style"
                    )
                    notes_btn = gr.Button("Create Study Notes", variant="primary")
                
                with gr.Column():
                    notes_output = gr.Textbox(
                        label="Study Notes",
                        lines=20,
                        interactive=False
                    )
            
            notes_btn.click(
                learning_assistant.create_study_notes,
                inputs=[note_style],
                outputs=[notes_output]
            )
        
        with gr.Tab("❓ Interactive Q&A"):
            with gr.Row():
                with gr.Column():
                    question_input = gr.Textbox(
                        label="Ask a Question",
                        placeholder="What would you like to know about the document?",
                        lines=3
                    )
                    qa_btn = gr.Button("Get Answer", variant="primary")
                
                with gr.Column():
                    qa_output = gr.Textbox(
                        label="Answer",
                        lines=15,
                        interactive=False
                    )
            
            qa_btn.click(
                learning_assistant.interactive_qa,
                inputs=[question_input],
                outputs=[qa_output]
            )
        
        gr.Markdown("""
        ## 🔧 Setup Instructions:
        1. Create a `.env` file in your project directory
        2. Add your Gemini API key: `GEMINI_API_KEY=your_api_key_here`
        3. Install requirements: `pip install -r requirements.txt`
        4. Run the app: `python app.py`
        
        ## 📚 How to Use:
        1. **Upload**: Start by uploading a PDF document
        2. **Explore**: Use different tabs to analyze your document
        3. **Learn**: Generate summaries, quizzes, and explanations
        4. **Study**: Create notes and ask questions
        """)
    
    return demo

if __name__ == "__main__":
    try:
        demo = create_interface()
        demo.launch(
            server_name="localhost",
            server_port=7861,
            share=False,
            debug=True
        )
    except Exception as e:
        print(f"Error starting the application: {e}")
        print("Make sure you have set up your .env file with GEMINI_API_KEY") 