from collections import Counter

inp = open("input.txt","r")
dict_be = open("/usr/share/dict/british-english")
dict_ae = open("/usr/share/dict/american-english")

words = set()

for line in dict_be:
	words.add(line.strip().lower())

for line in dict_ae:
	words.add(line.strip().lower())

dict_be.close()
dict_ae.close()

wrong = Counter()

for inp_word in inp:
	inp_word = inp_word.strip().lower()
	if not (inp_word in words or any(char.isdigit() for char in inp_word)):
		wrong[inp_word] += 1
			
inp.close()

with open("output.txt","w") as out:
	for item in reversed(wrong.most_common()):
		out.write(f"{item[0]}: {item[1]}\n")