## About Intuz
This library is maintained by [Intuz](https://www.intuz.com) — an AI-first software development company specializing in [generative-ai-development](https://www.intuz.com/generative-ai-development) and [machine-learning-development-services](https://www.intuz.com/machine-learning-development-services).
<br><br>

# Research Based Chatbot

## Problem Statement

Businesses across various sectors—such as pharmaceuticals, finance, technology, and manufacturing—struggle to efficiently extract actionable insights from the growing body of scientific literature. With the sheer volume of research papers, journals, and whitepapers being published every day, decision-makers often find it overwhelming and time-consuming to sift through vast amounts of information to identify relevant knowledge that could aid in solving business challenges. 

For instance, in the pharmaceutical industry, R&D teams spend countless hours reviewing research publications to identify breakthroughs in drug discovery, efficacy studies, or clinical trials. However, manually searching through these papers often results in missed insights, wasted resources, and delayed innovations. 

Similarly, businesses in other sectors often face difficulty understanding complex academic content that is highly technical and written in domain-specific jargon. 

---

## Challenges / Current Market Scenario

* **Overwhelming Information:** There is an explosion of scientific publications, and without proper filtering and summarization, businesses struggle to make use of relevant insights in real-time. 
* **Time-Consuming Process:** Sifting through research papers manually is a labor-intensive process. It can take weeks for a business team to identify relevant content to solve a specific use case, making it difficult to act quickly on new opportunities or challenges. 
* **Lack of Domain Expertise:** Even experienced professionals may find it challenging to comprehend highly specialized research in domains they are not familiar with. This can lead to misinterpretations or the inability to extract useful insights. 
* **Fragmented Information:** Research publications are scattered across various databases, journals, and repositories, making it difficult to access relevant content in one centralized location. 
* **Lack of Contextualization:** Research papers often present information in a very academic style, making it difficult to immediately see how it applies to a real-world business problem. 

---

## Solution: Generative AI Chatbot for Research Insights

The generative AI chatbot leverages advanced natural language processing (NLP) and machine learning algorithms to analyze vast amounts of research literature and generate concise, relevant, and actionable insights tailored to specific business use cases. 

### Key Features

* **Automated Research Digest:** The AI chatbot automatically scans uploaded research journals, identifies key findings, and creates summaries of research papers in easy-to-understand language, providing a quick overview of critical insights for business leaders. 

* **Customizable Queries:** Users can ask highly specific questions related to their business problems, and the chatbot will return answers based on the most relevant research, ensuring that the response is tailored to their exact needs. 

* **Real-Time Answering:** The generative AI can process large volumes of academic content almost instantly, providing real-time responses to user queries, drastically reducing the time spent on research. 

* **Cross-Disciplinary Knowledge:** By understanding the context of a user's question, the AI can bridge gaps between disciplines. For example, it could help a pharmaceutical company understand business implications from the intersection of medical research and regulatory frameworks. 

* **Contextualization of Research:** The AI bot helps users connect the findings in research papers to specific business problems, providing context that bridges academic insights with business goals. 

* **Continuous Learning:** As more research journals are uploaded, the chatbot continuously updates its knowledge base, ensuring it stays current with the latest trends, findings, and innovations. 

---

## Outcome / Results

* **Enhanced Decision-Making:** With instant access to the latest and most relevant research insights, business leaders can make informed decisions faster, allowing companies to capitalize on new opportunities, mitigate risks, and stay ahead of industry trends. 

* **Time and Cost Efficiency:** By automating the research process, businesses save valuable time and resources that would otherwise be spent manually combing through papers. This results in quicker time-to-market for new products, solutions, or services. 

* **Improved Collaboration:** The chatbot democratizes access to specialized knowledge, enabling cross-functional teams—R&D, marketing, regulatory, and product development—to collaborate effectively by speaking a common language facilitated by the bot. 

* **Scalability:** The AI chatbot can scale to handle large volumes of research, making it ideal for industries that produce massive amounts of new knowledge every day, such as healthcare, engineering, and AI. 

* **Business Growth:** Companies using the chatbot can drive innovation more effectively. For instance, a pharmaceutical company using the bot may discover new drug formulations or market applications faster than competitors, leading to increased revenue and market share. 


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
