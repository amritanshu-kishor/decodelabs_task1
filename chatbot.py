print("CHATBOT")

#using dictionaries cuz using if-else for longer code is messy
responses={
"hello":"hi",
"hey":"hello",
"who are you":"your assistant",
"am i rishu":"might be",
"what can you do":"bak bak",
"what is your name":"I am julius"
}


while True:

	user=input("YOU:")
	user=user.strip().lower()

	if user=="bye":
		print("Goodbye")
		break

	else:
		print("BOT:",responses.get(user,"Sorry,I am not able to answer that at the moment"))

