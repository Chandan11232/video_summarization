import os
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from langchain_community.document_loaders import YoutubeLoader
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

embedding_model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")


def build_qa_chain(url):
    loader = YoutubeLoader.from_youtube_url(
        url,
        add_video_info=False,
        language=["en", "hi"]
    )

    try:
        docs = loader.load()
    except Exception:
        return None, "Could not retrieve transcript."

    if not docs:
        return None, "No transcript found."

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(docs)

    vectorStore = FAISS.from_documents(splits, embedding_model)
    retriever = vectorStore.as_retriever()

    template = """Answer the question based ONLY on the following video transcript:
    {context}

    Previous Conversation:
    {chat_history}

    Question: {question}
    """
    prompt = ChatPromptTemplate.from_template(template)
    model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

    chain = (
        {
            "context": lambda x: retriever.invoke(x["question"]),
            "question": lambda x: x["question"],
            "chat_history": lambda x: x["chat_history"],
        }
        | prompt
        | model
        | StrOutputParser()
    )

    return chain, "your video"


@app.get("/")
async def root():
    html_path = os.path.join(os.path.dirname(__file__), "static", "index.html")
    with open(html_path, "r") as f:
        return HTMLResponse(content=f.read())


@app.post("/api/ask")
async def ask(request: Request):
    body = await request.json()
    url = body.get("url")
    question = body.get("question")
    chat_history = body.get("chat_history", "")

    if not url or not question:
        return JSONResponse({"error": "url and question are required"}, status_code=400)

    chain, error = build_qa_chain(url)
    if chain is None:
        return JSONResponse({"error": error}, status_code=400)

    response = chain.invoke({"question": question, "chat_history": chat_history})
    return {"answer": response}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8501)
