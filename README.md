
# 🤖 AI Research Assistant

An intelligent research assistant that helps you search the web, parse PDFs, and fetch knowledge from multiple sources using AI-powered tools.  

## 🚀 Features
- 🔍 **Web Search** – Uses SerpAPI (Google Search API) with Wikipedia fallback.  
- 📄 **PDF Parsing** – Extracts and processes content from PDF documents.  
- 🧠 **Agent Framework** – Modular design with backend agents and tools for research workflows.  
- 🌐 **Frontend + Backend** – Structured for full-stack development.  

## 📂 Project Structure
```

ai-research-assistant/
│── backend/
│   ├── agents/        # AI agents logic
│   ├── tools/         # Utilities (web search, pdf parser, etc.)
│   │   ├── pdf\_parser.py
│   │   ├── web\_search.py
│   ├── main.py        # Entry point
│   ├── requirements.txt
│── frontend/          # UI components (to be built)
│── venv/              # Virtual environment
│── .env               # Environment variables
│── README.md

````

## ⚙️ Setup & Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/roshaldsouza/AI-research-assistant.git
   cd AI-research-assistant
````

2. **Create Virtual Environment**

   ```bash
   python -m venv venv
   source venv/Scripts/activate   # On Windows
   source venv/bin/activate       # On Linux/Mac
   ```

3. **Install Dependencies**

   ```bash
   pip install -r backend/requirements.txt
   ```

4. **Set Environment Variables**

   * Create a `.env` file in the project root:

     ```
     SERPAPI_KEY=your_api_key_here
     ```

5. **Run the Backend**

   ```bash
   cd backend
   python main.py
   ```

## 🛠️ Tools

* **SerpAPI** – For web search results.
* **Wikipedia API** – As fallback for quick knowledge retrieval.
* **PyPDF2 / pdfminer.six** – For parsing PDFs.
* **Requests** – To fetch online content.

## 🧑‍💻 Development

* Python 3.12+
* VS Code recommended
* Modular design (agents + tools)

## 📌 Roadmap

* [ ] Add AI summarization for research results
* [ ] Enhance frontend with React/Next.js
* [ ] Implement multi-document query support
* [ ] Add citation generator

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you’d like to change.

## 📄 License

This project is licensed under the MIT License.

