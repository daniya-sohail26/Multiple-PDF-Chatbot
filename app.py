import streamlit as st
from dotenv import load_dotenv
from PyPDF2 import PdfReader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.chat_models import ChatOllama
from langchain_community.vectorstores import FAISS
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic.chains import ConversationalRetrievalChain
from htmlTemplates import css, bot_template, user_template
import os

#Project Working
#We will take PDF INPUT FROM THE USER multiple inputs, processes the entire corpus of text from the PDF and divide it into chunks, converts to embeddings which is simply a vector representation of the text which denotes the semantic meaning of the text after that we are going to store all the embedding information in a vector store (Pinecone, ChromaDB, Weaviate) and to retrieve relevant information similar in meaning ranked according to importance and sent to the the llm as context because the llm doesnt know what our pdfs hold so the llm processes the context and returns a structured answer and langchain helps do all of that.Langchain helps convert text to embeddings, push that to the vector database and pass context to the llm and get the answer back from the llm and display it to the user.

def get_pdf_text(pdf_docs):
    text=""
    for pdf in pdf_docs:
        pdf_reader=PdfReader(pdf)
        for page in pdf_reader.pages:
            text+=page.extract_text()
    return text

def get_text_chunks(raw_text):
    text_splitter=CharacterTextSplitter(    
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks=text_splitter.split_text(raw_text)
    return chunks


def get_vector_store(text_chunks):
    
    embedding_model = os.getenv("OLLAMA_EMBED_MODEL", "qwen3-embedding:4b")
    embeddings = OllamaEmbeddings(
        model=embedding_model,
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    )
    vector_store = FAISS.from_texts(texts=text_chunks, embedding=embeddings)
    return vector_store

def get_conversation_chain(vector_store):
    chat_model = os.getenv("OLLAMA_CHAT_MODEL", "mistral")
    llm = ChatOllama(
        model=chat_model,
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=0,
    )
    memory=ConversationBufferMemory(memory_key="chat_history", return_messages=True)
    conversation_chain=ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vector_store.as_retriever(),
        memory=memory
    )
    return conversation_chain

def handle_userinput(user_question):
    if st.session_state.conversation is None:
        st.warning("Please process your PDFs first.")
        return

    try:
        response = st.session_state.conversation({"question": user_question})
    except Exception as exc:
        st.error(
            "Chat request failed. Check Ollama service, OLLAMA_BASE_URL, and OLLAMA_CHAT_MODEL in your .env file. "
            f"Details: {exc}"
        )
        return

    st.session_state.chat_history = response.get("chat_history", [])

    for i, message in enumerate(st.session_state.chat_history):
        content = getattr(message, "content", str(message))
        if i % 2 == 0:
            st.markdown(user_template.replace("{{MSG}}", content), unsafe_allow_html=True)
        else:
            st.markdown(bot_template.replace("{{MSG}}", content), unsafe_allow_html=True)

def main():
    load_dotenv()  # Load environment variables from .env file
    st.set_page_config(page_title="Chat with Multiple PDFs", page_icon=":books:")
    st.markdown(css, unsafe_allow_html=True)

    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    st.header("Multiple PDF Chatbot :books:")
    user_question = st.text_input("Ask a question about your documents:")
    if user_question:
        handle_userinput(user_question)

    with st.sidebar:
        st.subheader("Your documents")
        pdf_docs=st.file_uploader("Upload your PDF files here and click on 'Process'", accept_multiple_files=True, type=["pdf"])
        
        if st.button("Process"):
            if not pdf_docs:
                st.warning("Please upload at least one PDF file.")
                return

            with st.spinner("Processing..."):
                # get raw pdf text
                raw_text=get_pdf_text(pdf_docs)

                # get the text chunks
                text_chunks=get_text_chunks(raw_text)
                

                # create the vector store
                vector_store= get_vector_store(text_chunks)
                st.session_state.vector_store = vector_store
                active_model = os.getenv("OLLAMA_EMBED_MODEL", "qwen3-embedding:4b")
                st.success(f"Documents processed with Ollama embeddings ({active_model}).")

                #create conversation chain
                st.session_state.conversation = get_conversation_chain(vector_store)

if __name__ == "__main__":
    main()