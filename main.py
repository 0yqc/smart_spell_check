import random
import re
import sys
from collections import Counter
from time import sleep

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
print()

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
	for item in reversed(wrong):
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

while True:
	print("🦆: Anything else I can help you with?")
	inp = input()
	nos = re.findall(r"\d+", inp)
	if inp.lower() in ("exit", "quit", "no"):
		sys.exit(0)
	elif len(nos) > 0:
		no = int(nos[0])
		print(f"🦆: Your {no}. most frequent mistake is {wrong[no][0]} with {wrong[no][1]} occurrences. No you know and can improve!")
	else:
		print("🦆: I'm just a duck with a duck IQ of 100. Don't hat on me. I don't know that yet. What I can do:")
		print("    - Quit the program with \"quit\" or \"exit\"")
		print("    - Give you stats about the n. most frequent mistake.")