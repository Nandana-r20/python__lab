list1 = list(map(int, input("enter list1:").split()))

list2 = list(map(int, input("enter list2:").split()))

if len(list1) == len(list2):
    print("same length")
else:
    print("not same length")

if sum(list1) == sum(list2):
    print("same sum")
else:
    print("not same sum")

list3 = [x for x in list1 if x in list2]

print("same members:", list3)
