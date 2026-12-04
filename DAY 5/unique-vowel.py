
#count unique vowels
text = input("Enter the text you want to count the vowels for: ")
vowels = "aeiou"
vowel_list = []
count=0
for char in text:
    if char in vowels:
        if char not in vowel_list:
            vowel_list.append(char)
            count += 1

print(f'The number of unique vowels in the text is {count}')
print(f'The unique vowels in the text are: {vowel_list}')