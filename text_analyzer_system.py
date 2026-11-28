# Mini Project  Text Analyzer System

print("================================")
print("       TEXT ANALYZER SYSTEM"     )
print("================================")
#input user paragraph
text =input("\nEnter the paragraph:")
clean_text=" ".join(text.split())

#counting the caracter ,word ,sent.
total_char=len(clean_text)
total_word=len(clean_text.split())
total_sent=0
#Why zero?
#Because we haven't counted any sentences yet.

for char in clean_text:
    if char in ".!?":
        total_sent += 1

'''count vowel, consonant, digit, special character'''
vowel_count = 0
consonant_count = 0
digit_count = 0
special_count = 0

for char in clean_text:
    if char.lower() in "aeiou":
        vowel_count += 1
    elif char.isalpha():
        consonant_count += 1   #consonant mahanje vowel nahi baki character
    elif char.isdigit():
        digit_count += 1
    else:
        special_count += 1
#convert text into uppercase and lowercase
uppercase_text = clean_text.upper()
lowercase_text = clean_text.lower()

#search for a specific word in the text
search_word = input("Enter a word to search: ")
if search_word in clean_text:
    print(f"The word '{search_word}' is present in the text.")
else:
    print(f"The word '{search_word}' is not present in the text.")



print(f"Total characters: {total_char}")
print(f"Total words: {total_word}")
print(f"Total sentences: {total_sent}")
print(f"Total vowels: {vowel_count}")
print(f"Total consonants: {consonant_count}")
print(f"Total digits: {digit_count}")
print(f"Total special characters: {special_count}")
print(f"Uppercase text: {uppercase_text}")
print(f"Lowercase text: {lowercase_text}")

print("\nText After Removing Extra Spaces:")
print(clean_text)

print("\n===============================")
print("       END OF ANALYSIS"     )
print("===============================")