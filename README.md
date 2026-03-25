## About Intuz
This library is maintained by [Intuz](https://www.intuz.com) — an AI-first software development company specializing in [generative-ai-development](https://www.intuz.com/generative-ai-development) and [machine-learning-development-services](https://www.intuz.com/machine-learning-development-services).
<br><br>

# Gen AI Research Assistant

A document-based QA system that leverages AI to analyze research papers and generate summaries, business insights, and industrial impact analyses.

## Description

The Gen AI Research Assistant is a Streamlit-based application designed to revolutionize how users interact with research papers and documents. It uses semantic search with FAISS indexing and the Gemini AI model to provide:

1. **Document Analysis**: Upload and process PDF, Word, or text documents
2. **Smart Summarization**: Generate concise or detailed summaries of research papers
3. **Business Insights**: Extract actionable recommendations and applications from documents
4. **Industry Impact Analysis**: Understand how research findings affect different sectors
5. **Interactive QA**: Ask specific questions about the uploaded documents and get AI-powered answers

The system creates embeddings of document chunks using the SentenceTransformer model and uses FAISS for efficient similarity search, allowing for contextually relevant responses to user queries.

## Getting Started

### Dependencies

* Python 3.8+
* Required libraries:
  * streamlit
  * faiss-cpu (or faiss-gpu for CUDA support)
  * sentence-transformers
  * google-generativeai
  * PyPDF2
  * python-docx
  * numpy
  * torch
  * python-dotenv

### Installing

1. Clone the repository:
```
git clone https://github.com/yourusername/gen-ai-research-assistant.git
cd gen-ai-research-assistant
```

2. Install the required dependencies:
```
pip install -r requirements.txt
```

3. Create an `.env` file in the project root with your Google API key:
```
GOOGLE_API_KEY=your_gemini_api_key_here
```

### Executing program

1. Run the Streamlit application:
```
streamlit run app.py
```

2. Using the application:
   * Upload documents using the sidebar file uploader
   * Choose from Summary, Business Insights, or Industry Impact analysis
   * Select a formatting option for summaries
   * Click "Generate" to process the documents
   * Use the QA section to ask specific questions about your documents

## Features

* **Document Processing**: Handles PDF, DOCX, and TXT files
* **Semantic Search**: Uses FAISS for efficient similarity search
* **Multiple Analysis Modes**:
  * Summary (Concise, Detailed, Bullet points, Easy to understand)
  * Business Insights
  * Impact on Industries
* **Interactive QA**: Ask questions about your documents
* **Chat History**: Keep track of previous questions and answers

## Technical Details

* **Embedding Model**: all-mpnet-base-v2 (SentenceTransformer)
* **LLM**: Google Gemini 1.5 Flash
* **Indexing**: FAISS vector database
* **Text Processing**: Overlapping chunk creation for context preservation
* **UI**: Streamlit-based interface

## Requirements File

Create a `requirements.txt` file with the following dependencies:

```
streamlit
faiss-cpu
sentence-transformers
google-generativeai
PyPDF2
python-docx
numpy
torch
python-dotenv
```

## Notes

* CUDA support is automatically detected if available
* Documents are processed and indexed only once, with results being stored for future use
* The application provides citations from the original documents when answering questions
