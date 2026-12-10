import random
import time
possibleOptions = ["It is certian!!", "It is decidedly so!!", "Without a doubt!!", "You may rely on it!!", "As I see it, yes!!", "Most likely!!", "Outlook good!!", "Yes!!", "Signs point to yes!!", "go ahead!!", "Reply hazzy, try agian.", "Ask agian later.", "Better not to tell.", "Cannot predict now.", "Concentrate and ask agian.", "DO NOT count on it!", "My reply is NO!", "My sorces say NO", "Outlook NOT so good", "Very doubtful."]
possibleReply = random.choice(possibleOptions)
#answering
print()
answer = input("What is your question : ")
print("...")
time.sleep(random.randint(1, 3))
print("Thinking.", end="", flush=True)
time.sleep(0.75)
print(".", end="", flush=True)
time.sleep(0.65)
print(".")
time.sleep(.5)
print("" + str (possibleReply)) 
