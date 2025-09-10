import gradio as gr
from .chains.rag_chain import get_rag_chain
# from .ingestion.embed_memory import add_to_memory

# Initialize chain
rag_chain = get_rag_chain()


def chatbot(user_input, history):
	# Run RAG pipeline
	response = rag_chain.invoke({
		"question": user_input,
		# Do not pass UI chat_history; let chain memory manage it
	})

	answer = response["answer"]

	# Store user input + answer in long-term memory
	# add_to_memory(f"User: {user_input}")
	# add_to_memory(f"Bot: {answer}")

	return answer

# Gradio UI
with gr.Blocks() as demo:
	gr.Markdown("## 🛠️ Plumbing Guide RAG Chatbot")

	chatbot_ui = gr.Chatbot()
	msg = gr.Textbox(placeholder="Ask about plumbing...")

	def respond(message, chat_history):
		answer = chatbot(message, chat_history)
		chat_history.append((message, answer))
		return "", chat_history

	msg.submit(respond, [msg, chatbot_ui], [msg, chatbot_ui])

if __name__ == "__main__":
	demo.launch()
