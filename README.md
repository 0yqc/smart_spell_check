# Smart Spell Checker

"nowadays everything is smart, ain't it?" ~ a very wise 🦆 (probably)

Mainly just me wanting to have a spell checker I can customise to my liking using code.

Treats input as one word per line, preprocess everything else previously.

And set up dictionary files. Pretty self-explanatory. Ask AI where to find them on your machine. Needs files where there's one word per line in txt format. I have used both BE and AE as my inputs are mixed.

Output is each word not found in the dictionaries along with a count how often it was found. One of my first approaches to rule out probable words just not in the dictonary but correct in the context.

More to come soon™-ish.

## New-comers welcome!

### Change dictonaries

Depending on your OS, you should have dictionary files somewhere. A research can reveal where that is. Copy the path to that file and add it at the top of the document.

For every dictionary, there is three parts in the code:

1. Opening the file
2. Adding it to the master Set
3. Closing the file

If you need more or less dictonaries, you will need to change all three sections accordingly.

### Input/Output

The input must always be in `input.txt`, the output will be in `output.txt`. The input file must contain one word to check on every line. To achieve this, you can open your file inside a text editor and replace all punctuation with a blank string (to remove them) and replace all spaces with newlines.

### Resetting stats

If you want to reset the stats for any reason, all are just stored in `stats.txt`. The first line is the total times you used the program, the second line the total number of all words checked and the third the total number of wrong words. The percentages are always calculated live in the code and are not stored.

### Changing what the duck says

If you want to make the duck say something else, that's the easiest change in code you can do. Just find the `print()` statements starting with the duck emoji. You can change the text to your liking and all stats are included inside these brackets: `{}`. Modify around as you like!

### Changing the Duck Bot

This is a more complicated change. In the end, there is a little LLM-like chat with the holy 🦆. With if/else statements you can just add a new thing the duck can do.

### Questions?

I'd be more than happy to help you learn what my code does and improve it. Any questions or calls for help can be sent to me at [luna_hagemann@gmx.de](mailto:luna_hagemann@gmx.de?subject=Help with your smart spell check)!