#vowel counter 
text = input("Enter a string: ")
vowels = "aeiouAEIOU"   
count = 0
vowel_list=[]
for char in text:
    if char in vowels:
        count += 1
        vowel_list.append(char)
print(f"Number of vowels in the string: {count}")
print(f"Vowels found: {vowel_list}")