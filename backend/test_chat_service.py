from services.chat_service import chat_service

chat_service.add_message(

    "user",

    "What is Python?"

)

chat_service.add_message(

    "assistant",

    "Python is a programming language."

)

print()

print(chat_service.get_history())

print()

print(chat_service.conversation_text())