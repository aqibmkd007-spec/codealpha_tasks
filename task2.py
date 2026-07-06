print("Hi im a chatbot")
print("type bye to stop")

msg = input("you: ")

while msg != "bye":
    if msg == "hi" or msg == "hello":
        print("chatbot: hello")
    elif msg == "how are you":
        print("chatbot: I am fine")
    else:
        print("chatbot: I dont understand")
    
    msg = input("you: ")

print("chatbot: bye bye")