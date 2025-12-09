
#simple ai chat automation program

while True:
    message = input("customer = ")
    msg = message.lower()

    if "bye" in msg:
        print("thank you for chatting with us!")
        print("good bye,sir!")
        break
    elif "price" in msg:
        print("our price start with 500 taka,sir!")
    elif "location" in msg:
        print("our location is mirpur-10,sir!")
    else:
        print("thank you for your message!")
        print("please wait a min to respond our salesman")


