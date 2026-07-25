from app.rag.pipeline import ChatPipeline

chatbot = ChatPipeline()

question = "What are your opening hours?"

response = chatbot.ask(question)

print("\nANSWER\n")

print(response["answer"])

print("\nSOURCES\n")

for source in response["sources"]:
    print(source)