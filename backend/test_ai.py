from services.ai_service import ask_ai

print("="*60)

print("AI Provider Test")

print("="*60)

response = ask_ai(

    "Explain Artificial Intelligence."

)

print()

print("Provider : ",response["provider"])

print()

print("Time : ",response["timestamp"])

print()

print(response["answer"])