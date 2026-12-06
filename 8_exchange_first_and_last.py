string = input("Enter string: ")

n = len(string)

first = string[0]

last = string[-1]

mod_str = last + string[1:-1] + first

print("Modified string:",mod_str)
