from llama_index.core.agent.workflow import FunctionAgent
from llama_index.tools.google import GmailToolSpec
from dotenv import load_dotenv

load_dotenv()

tool_spec = GmailToolSpec()
# agent = FunctionAgent(llm=llm, tools=tool_spec.to_tool_list())
print(tool_spec.to_tool_list())