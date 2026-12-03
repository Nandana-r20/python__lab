s=input("Enter the word: ")
vowels=['a','e','i','o','u']
print("vowels",vowels)
print("\n word",s)
found=set([letter for letter in s if letter in vowels])
print("\n \n vowels in",s,":",found)
