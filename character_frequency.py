input_string=input("Enter a string: ")
char_freq={}
for char in input_string:
    char_freq[char]=char_freq.get(char,0)+1
print(f"Character frequencies in '{input_string}' :")
for char,count in char_freq.items():
    print(f"{char} occurs {count} times.")
