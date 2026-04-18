from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import YoutubeLoader
from langchain_community.document_loaders.youtube import TranscriptFormat
from langchain_experimental.text_splitter import SemanticChunker 
from langchain_chroma import Chroma
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel,RunnablePassthrough,RunnableLambda



load_dotenv()


#llm model used for chat 
Model = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")

#Embedding model used for creating embeddings
EmbeddingModel = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

StrParser = StrOutputParser()

#vector used for storing embedding
vector_store = Chroma(
    embedding_function=EmbeddingModel,
    persist_directory='chroma_db',
    collection_name='sample'
)

#input Prompt containing context and user query
Prompt = PromptTemplate(
  template =  """
    You are a helpful assistant 
    Answer only form the provided transcript only
    If the context is insufficient jusy say i dont know

    {context}
    Question:{query}
    """,
    input_variables=['context','query']
)

#taking yotube url and query as input 
YoutubeUrl = input("🔗Enter Youtube Url: ")
Query = input("🕹️Enter Query: ")

#splitter for splitting the transcript 
splitter = SemanticChunker(
    EmbeddingModel,
    breakpoint_threshold_type="percentile",  # default
    breakpoint_threshold_amount=95
)

#Document loader for loading transcript from the youtube url
try:
    Loader = YoutubeLoader.from_youtube_url(
        YoutubeUrl,
        add_video_info=False,
    )

    TranscriptDocument = Loader.load()

     
except Exception as e:
    print(e)

#splitting the transcript into chunks
DocumentList = splitter.split_documents(TranscriptDocument)

#storing the chunks in VectorDb
vector_store.add_documents(DocumentList)

#retrieving the Context according to the query
retriver = vector_store.as_retriever(search_type="similarity",search_kwargs={"k":4})

#Concatinating the Content in the document list into a single string
def format_retieved_doc(RetrievedDocument):
    contextText  ="\n\n".join(doc.page_content for doc in RetrievedDocument)
    return contextText


# parallel chain which give the query and the formatted context
ParallelChain = RunnableParallel({
    "query":RunnablePassthrough(),
    "context": retriver | RunnableLambda(format_retieved_doc)
})

SequentialChain = Prompt | Model | StrParser

ExecutableChain = ParallelChain | SequentialChain

Output = ExecutableChain.invoke(Query)

print("🤖AI: ",Output)

































