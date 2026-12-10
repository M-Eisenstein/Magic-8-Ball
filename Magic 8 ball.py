import random
import time
possibleOptions = ["It is certian!!", "It is decidedly so!!", "Without a doubt!!", "You may rely on it!!", "As I see it, yes!!", "Most likely!!", "Outlook good!!", "Yes!!", "Signs point to yes!!", "go ahead!!", "reply hazzy., try agian.", "Ask agian later.", "Better not to tell.", "Cannot predict now.", "Concentrate and ask agian.", "DO NOT count on it!", "My reply is NO!", "My sorces say NO", "Outlook NOT so good", "Very doubtful"]
possibleReply = random.choice(possibleOptions)
#answering
print()
answer = input("What is your question : ")
time.sleep(4)
print()
print("" + str (possibleReply)) 
