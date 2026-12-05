# Project 3: Word Analysis Tool
# Practice string methods, loops, conditions, lists, and sets.

# Ask the user for a sentence. input 

# Analyze:

# Character count (excluding spaces) len
# Word count split 
# Unique words (set) 
# Longest word sort 
# 👉 Hint: Use split(), len(), set().

sentence= input("Enter your message:")
print(f"you have {len(sentence)} character in your message. ")
sentence_list=sentence.split()
print(f"there are {len(sentence_list)} words in your message")
unique_words=list(set(sentence_list))
print(f"your unique words are {unique_words}")

longest_word=""
for word in sentence_list:
    if(len(word)> len(longest_word)):
        longest_word=word
print(f"your longest word is {longest_word}")
    



