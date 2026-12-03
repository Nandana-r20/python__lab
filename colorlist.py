list1=set()

list2=set()

n1=int(input("Enter the number of colors in List1: "))

print("Enter the colors in LIST1: ")

for i in range(n1):
    list1.add(input())

n2=int(input("Enter the number of colors in List2: "))

print("Enter the colors in LIST2: ")

for i in range(n2):
    list2.add(input())

print("COLORS IN LIST1 NOT IN LIST2: ",list1-list2)
