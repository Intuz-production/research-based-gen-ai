## About Intuz
This library is maintained by [Intuz](https://www.intuz.com) — an AI-first software development company specializing in [generative-ai-development](https://www.intuz.com/generative-ai-development) and [machine-learning-development-services](https://www.intuz.com/machine-learning-development-services).
<br><br>

# Research-Based Chatbot

## Problem Statement

Businesses across various sectors — pharmaceuticals, finance, technology, and manufacturing — struggle
to efficiently extract actionable insights from the growing body of scientific literature. With the
sheer volume of research papers, journals, and whitepapers published every day, decision-makers find
it overwhelming and time-consuming to sift through vast amounts of information to identify relevant
knowledge that could aid in solving business challenges.

For instance, R&D teams in the pharmaceutical industry spend countless hours reviewing publications
to identify breakthroughs in drug discovery, efficacy studies, or clinical trials. Manual searching
often results in missed insights, wasted resources, and delayed innovations. Businesses in other
sectors face similar difficulty understanding complex academic content written in domain-specific jargon.

---

## 🚧 Challenges / Current Market Scenario

**Overwhelming Information**
An explosion of scientific publications means that without proper filtering and summarisation,
businesses struggle to make use of relevant insights in real-time.

**Time-Consuming Process**
Sifting through research papers manually is labour-intensive. It can take weeks for a business team
to identify content relevant to a specific use case, making it difficult to act quickly on new
opportunities or challenges.

**Lack of Domain Expertise**
Even experienced professionals may struggle to comprehend highly specialised research outside their
primary domain, leading to misinterpretations or an inability to extract useful insights.

**Fragmented Information**
Research publications are scattered across various databases, journals, and repositories, making
centralised access to relevant content difficult.

**Lack of Contextualisation**
Research papers are written in an academic style that makes it difficult to immediately see how
findings apply to a real-world business problem.

---

## 💡 Solution: Generative AI Chatbot for Research Insights

The generative AI chatbot leverages advanced natural language processing (NLP) and machine learning
to analyse vast amounts of research literature and generate concise, relevant, and actionable insights
tailored to specific business use cases.

### Key Features

| Feature | Description |
|---|---|
| **Automated Research Digest** | Automatically scans uploaded journals, identifies key findings, and creates plain-language summaries for business leaders |
| **Customisable Queries** | Users ask specific questions about their business problems; the chatbot returns answers grounded in the most relevant research |
| **Real-Time Answering** | Processes large volumes of academic content almost instantly, drastically reducing manual research time |
| **Cross-Disciplinary Knowledge** | Bridges gaps between disciplines — e.g. helping a pharma company connect medical research with regulatory frameworks |
| **Contextualisation of Research** | Links paper findings to specific business problems, bridging academic insights with business goals |
| **Continuous Learning** | Updates its knowledge base as new journals are uploaded, staying current with the latest trends and innovations |

---

## ✅ Outcomes & Results

**Enhanced Decision-Making**
Instant access to relevant research insights allows business leaders to make informed decisions faster
— capitalising on new opportunities, mitigating risks, and staying ahead of industry trends.

**Time and Cost Efficiency**
Automating the research process saves valuable time and resources otherwise spent manually combing
through papers, resulting in quicker time-to-market for new products, solutions, or services.

**Improved Collaboration**
The chatbot democratises access to specialised knowledge, enabling cross-functional teams — R&D,
marketing, regulatory, and product development — to collaborate effectively through a shared
knowledge layer.

**Scalability**
Handles large volumes of research at scale, making it ideal for high-output industries such as
healthcare, engineering, and AI.

**Business Growth**
Companies leveraging the chatbot can drive innovation more effectively. For example, a pharmaceutical
company may discover new drug formulations or market applications faster than competitors, leading
to increased revenue and market share.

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
