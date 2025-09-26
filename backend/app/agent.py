
import os
from dotenv import load_dotenv
from langchain.chains import ConversationChain
from langchain.chat_models import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.prompts.prompt import PromptTemplate

load_dotenv()

# Get the API key from the environment
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

# Set up the language model
llm = ChatOpenAI(temperature=0.7, openai_api_key=api_key)

# Create a prompt template
template = """
The following is a friendly conversation between a human and an AI.
The AI is a healthcare appointment scheduling assistant.
The AI should be polite and helpful.

Current conversation:
{history}
Human: {input}
AI:"""

PROMPT = PromptTemplate(input_variables=["history", "input"], template=template)

# Create a conversation chain
chain = ConversationChain(
    llm=llm,
    prompt=PROMPT,
    verbose=True,
    memory=ConversationBufferMemory(human_prefix="Human"),
)

def get_response(user_input: str) -> str:
    """
    Get a response from the chatbot.
    """
    return chain.predict(input=user_input)
