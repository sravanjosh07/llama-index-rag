from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.core import Settings
from dotenv import load_dotenv
load_dotenv()

# Enable debug mode
import logging
import sys

logging.basicConfig(stream=sys.stdout, level=logging.DEBUG)
logging.getLogger().addHandler(logging.StreamHandler(stream=sys.stdout))

documents = SimpleDirectoryReader(input_dir="/Users/sravan/Documents/agents/LlamaIndex/checking_li/Data").load_data()
index = VectorStoreIndex.from_documents(documents=documents)

# Create query engine with verbose output
query_engine = index.as_query_engine(verbose=True)

response = query_engine.query(" what is Basic RAG?")
print(response)