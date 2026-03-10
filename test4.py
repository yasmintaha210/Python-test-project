import string
text = """Lorem ipsum dolor sit amet, consectetur adipiscing elit. 
Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. 
Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. 
Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. 
Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."""

text = text.lower()
for p in string.punctuation:
    text = text.replace(p, "")

words = text.split()

word_count = {}

for word in words:
    if word in word_count:
        word_count[word] +=1
    else:
        word_count[word] = 1

most_frequent_word = None
max_count = 0

for word, count in word_count.items():
    if count > max_count:
      max_count = count
      most_frequent_word = word

print("most_frequent_word:", most_frequent_word)
print("frequenty:", max_count)
