import random
import re
import sys
from collections import Counter
from time import sleep

settings = {
	"bot": True,
	"sort": "asc"
}

inp = open("input.txt", "r")
dict_be = open("/usr/share/dict/british-english")
dict_ae = open("/usr/share/dict/american-english")

words = set()

for line in dict_be:
	words.add(line.strip().lower())

for line in dict_ae:
	words.add(line.strip().lower())

dict_be.close()
dict_ae.close()

print(f"Whenever there is a wrong word, the holy 🦆 (which is already {random.randint(100,1000)} years old) will be very annoyed and shout at you!")
sleep(0.5)
input("ya ready for critique?")

wrong = Counter()
total = 0
total_wrong = 0

for inp_word in inp:
	inp_word = inp_word.strip().lower()
	total += 1
	if not (inp_word in words or any(char.isdigit() for char in inp_word)):
		wrong[inp_word] += 1
		print(f"\a🦆: Quack! \"{inp_word}\" is not written that way! This is the {wrong[inp_word]}. time you messed up that word!")
		total_wrong += 1

inp.close()

wrong = wrong.most_common()

sleep(0.5)
print()
print(f"🦆: Your most common mistake was \"{wrong[0][0]}\". You managed to write that word wrong a whopping {wrong[0][1]} times!")
sleep(0.5)
print(f"🦆: Followed by \"{wrong[1][0]}\" with {wrong[1][1]} wrong occurrences.")
sleep(0.5)
print(f"🦆: In total, you made {total_wrong} mistakes in your text. That is an error quote of {int(total_wrong / total * 100)}%. Think about that!")

with open("output.txt", "w") as out:
	if settings["sort"] == "asc":
		for item in reversed(wrong):
			out.write(f"{item[0]}: {item[1]}\n")
	else:
		for item in wrong:
			out.write(f"{item[0]}: {item[1]}\n")

with open("stats.txt", "r") as stats:
	stimes = int(stats.readline()) + 1
	stotal = int(stats.readline()) + total
	stotal_wrong = int(stats.readline()) + total_wrong
	with open("stats.txt", "w") as wstats:
		wstats.write(f"{stimes}\n{stotal}\n{stotal_wrong}")

sleep(0.5)
print(f"🦆: Since I have moved into your laptop, I had to check {stotal} words over {stimes} sessions. Of all words, you made mistakes in {stotal_wrong} words. That is a total error quote of {int(stotal_wrong / stotal * 100)}%. I'll be glad to continue being your slave!")
sleep(0.5)

if settings["bot"]:
	last_word = "n/a"
	last_count = "n/a"
	while True:
		print("🦆: Anything else I can help you with?")
		inp = input()
		nos = re.findall(r"\d+", inp)
		if inp.lower() in ("exit", "quit", "no"):
			sys.exit(0)
		elif len(nos) > 0:
			no = int(nos[0])
			print(f"🦆: Your {no}. most frequent mistake is {wrong[no][0]} with {wrong[no][1]} occurrences. No you know and can improve!")
			last_word = wrong[no][0]
			last_count = wrong[no][1]
		elif "joke" in inp.lower():
			jokes = [
				# Duck jokes
				"Why do ducks have feathers? To cover their butt quacks!",
				"What do you call a duck that gets all A's? A wise quacker!",
				"Why did the duck become a comedian? Because he had the best quack-ups!",
				"What time does a duck wake up? At the quack of dawn!",
				"What do ducks eat with soup? Quackers!",
				"Why did the duck cross the road? Because the chicken had the day off!",
				"What do you call a duck that steals? A robber ducky!",
				"Why are ducks so good at poker? They never show their bills!",
				"What do you call a duck detective? Sherlock Quacks!",
				"Why don't ducks ever get lost? They always follow the quack!",
				"What do you call a duck that loves making jokes? A wise quacker!",
				"Why did the duck get a job at the bank? He was good with bills!",
				"What's a duck's favorite computer program? Duckumentation!",
				"What do you call a duck that likes to tell stories? A quack narrator!",
				"Why did the duck sit on the clock? He wanted to be on time!",
				"What's a duck's favorite snack? Cheese and quackers!",
				"Why are ducks such good musicians? They have perfect bill-ance!",
				"What do you call a duck that works in IT? A tech-quacker!",
				"Why did the duck go to therapy? He had too many bottled-up quacks!",
				"What's a duck's favorite subject in school? Duck-tionary!",
				"What do ducks say when they order food? Put it on my bill!",
				"Why did the duck become a programmer? He was great at debugging!",
				"What do you call a duck in a courtroom? A legal quacker!",
				"Why are ducks so calm? They just let things roll off their backs!",
	
				# Classic dad jokes
				"I only know 25 letters of the alphabet. I don't know y.",
				"Why don't skeletons fight each other? They don't have the guts.",
				"I used to hate facial hair, but then it grew on me.",
				"What do you call a fake noodle? An impasta!",
				"Why did the scarecrow win an award? Because he was outstanding in his field!",
				"I told my wife she was drawing her eyebrows too high. She looked surprised.",
				"What do you call cheese that isn't yours? Nacho cheese!",
				"Why can't you trust atoms? They make up everything!",
				"I used to be addicted to soap, but I'm clean now.",
				"What did the ocean say to the beach? Nothing, it just waved.",
				"Why did the bicycle fall over? It was two-tired!",
				"I don't trust stairs. They're always up to something.",
				"What do you call a sleeping bull? A bulldozer!",
				"Why did the tomato blush? Because it saw the salad dressing!",
				"I ordered a chicken and an egg online. I'll let you know.",
				"What do you call a bear with no teeth? A gummy bear!",
				"Why did the computer go to the doctor? It had a virus!",
				"I told my computer I needed a break. Now it won't stop sending me KitKat ads!"
			]
			print(f"🦆: {random.choice(jokes)} (generated by AI)")
		elif "save" in inp.lower():
			with open("remembered.txt","a") as remembered:
				remembered.write(f"{last_word}: {last_count}")
		else:
			print("🦆: I'm just a duck with a duck IQ of 100. Don't hat on me. I don't know that yet. What I can do:")
			print("    - Quit the program with \"quit\" or \"exit\"")
			print("    - Give you stats about the n. most frequent mistake.")
			print("    - tell you a joke")
			print("    - remember the last word you asked me about with \"save\"")