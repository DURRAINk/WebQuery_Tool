# WebQuery (RAG-powered Web Query Tool)


---

## 🚀 Features
- Input one or more URLs and automatically ingest their content.
- Build a vector store using embeddings (e.g., Hugging Face or OpenAI).
- Ask natural language questions and receive answers backed by the ingested data.
- Simple, interactive UI powered by Streamlit.

---

## 📦 Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/DURRAINk/Web_Query_Tool.git
cd Web_Query_Tool
```

### 2. Create a virtual environment
```bash
# Using venv
python -m venv .venv
source .venv/bin/activate   # On Linux/Mac
.venv\Scripts\activate    
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set environment variables
In the .env file in the project root replace your API key with 'your_huggingface_key_here':
```bash 
HUGGINGFACEHUB_API_TOKEN=your_huggingface_key_here
```
Get your own API key from https://huggingface.co/settings/tokens

## Usage
Run the app:
```bash
streamlit run app.py
```

## Project Structure
    ├── app.py              # Streamlit entry point
    ├── wqt.ipynb           # Notebook for experimenting
    ├── .env                # for storing environment variables
    ├── requirements.txt    # Python dependencies
    └── README.md           # Project documentation

## Thankyou !