print("===== CUSTOMER SERVICE CHATBOT =====")
print("Welcome! How can I assist you?")
print("Type 'bye' to exit.")

while True:
    user = input("\nYou: ").lower().strip()

    if user in ["bye", "exit", "quit"]:
        print("Bot: Thank you for visiting!")
        break
    elif user in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you?")
    elif "cancel" in user:
        print("Bot: Visit My Orders to cancel.")
    elif "delivery" in user:
        print("Bot: Delivery takes 3-5 working days.")
    elif "refund" in user:
        print("Bot: Refunds take 5-7 working days.")
    elif "order" in user:
        print("Bot: Please enter your order ID.")
    elif "payment" in user:
        print("Bot: We accept UPI, cards and cash.")
    elif "return" in user:
        print("Bot: Returns are allowed within 7 days.")
    elif "contact" in user:
        print("Bot: Please contact our support team.")
    elif "thank" in user:
        print("Bot: You are welcome!")
    else:
        print("Bot: Sorry, please try another question.")
