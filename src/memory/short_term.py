"""
Short-term memory: keeps last 5 turns in RAM
"""

try:
	# LangChain >= 0.2 often places integrations in langchain_community
	from langchain_community.memory import ConversationBufferWindowMemory  # type: ignore
except Exception:
	# Fallback for older versions
	from langchain.memory import ConversationBufferWindowMemory  # type: ignore


def get_short_term_memory():
	return ConversationBufferWindowMemory(
		k=5,
		return_messages=True,
		memory_key="chat_history",
		input_key="question",
		output_key="answer",
	)
