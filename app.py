# importing necessary libraries and modules
import streamlit as st
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_huggingface import HuggingFaceEndpoint , ChatHuggingFace, HuggingFaceEndpointEmbeddings
import dotenv
import os

dotenv.load_dotenv()    

text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(chunk_size=1000, chunk_overlap=200)

model = "sentence-transformers/all-mpnet-base-v2"
hf = HuggingFaceEndpointEmbeddings(
    model=model,
    task="feature-extraction",
    huggingfacehub_api_token= os.getenv("HUGGINGFACEHUB_API_TOKEN") ,
)

endpoint = HuggingFaceEndpoint(repo_id='openai/gpt-oss-120b',
                         huggingfacehub_api_token=os.getenv('HUGGINGFACEHUB_API_TOKEN'))
llm = ChatHuggingFace(llm=endpoint)

# The RAG bot function
def rag_bot(question: str, retriever) -> dict:
    
    docs = retriever.invoke(question)
    docs_string = "".join(doc.page_content for doc in docs)
    instructions = f"""You are a helpful assistant who is good at analyzing source information and answering questions.
       Use the following source documents to answer the user's questions.
       If you don't know the answer, just say that you don't know.
       Use three sentences maximum and keep the answer concise.

    Documents:
    {docs_string}"""

    ai_msg = llm.invoke([
            {"role": "system", "content": instructions},
            {"role": "user", "content": question},
        ],
    )
    return ai_msg.content

## Streamlit app configuration and layout
st.set_page_config(page_title="Web Query Tool", page_icon=":chart_with_upwards_trend:")
st.title("Web Query Tool")
if "urls" not in st.session_state:
    st.session_state.urls = []

if "vec_db" not in st.session_state:
    st.session_state.vec_db = None

# Create a sidebar for URL input
sidebar = st.sidebar
sidebar.header("Input Parameters")
urls = [sidebar.text_input("Enter the URL of the first document:"),
        sidebar.text_input("Enter the URL of the second document:"),
        sidebar.text_input("Enter the URL of the third document:")]
if sidebar.button("submit URLs"):
    urls = [url for url in urls if  url.strip() != '']
    if urls == []:
        sidebar.warning("Please enter at least one URL.")
    else:
        st.session_state.urls = urls
        sidebar.success("URLs submitted successfully!")
        web_loader = WebBaseLoader(st.session_state.urls)
        documents = web_loader.load()
        texts = text_splitter.split_documents(documents)
        vectorstore = InMemoryVectorStore.from_documents(texts, hf)
        st.session_state.vec_db = vectorstore

query = st.chat_input("Ask a question about the documents:")
if query:
    st.write(f"**You asked**: {query}")
        
    retriever = st.session_state.vec_db.as_retriever(k=2)
    with st.spinner("Generating answer..."):
        response = rag_bot(query, retriever)
    st.write(f"**Answer**: {response}")
    