import os

# Turn LangSmith tracking ON
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_API_KEY"] = "Langsmith key"   # <-- paste your key
os.environ["LANGSMITH_PROJECT"] = "traced_app.py"          # runs are grouped under this name
os.environ["OPENAI_API_KEY"] = "Open ai api key"          # <-- paste your key

print("LangSmith is connected!")

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


llm = ChatOpenAI(model_name="gpt-4o-mini")

prompts = ["What is Blockchain ? Explain in two sentences.",

    "Explain five Benefits of Blockchain in everyday life with examples.",

    "Explain how Blockchain is transforming healthcare, education, banking and transportation. Include practical examples, benefits, challenges and future opportunities for each industry."]

for I in prompts:
    response = llm.invoke(I)
    print(f"Prompt: {I}\n")
    print(f"Response: {response.content}\n")
    print(f"Input tokens: {response.usage_metadata['input_tokens']}")
    print(f"Output tokens: {response.usage_metadata['output_tokens']}")
    print(f"Total tokens: {response.usage_metadata['total_tokens']}")
    print(f"Model name: {response.response_metadata['model_name']}")
    print(f"Finish reason: {response.response_metadata['finish_reason']}")
    print("=" * 80)