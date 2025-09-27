CustomerId = [4263, 765, 8763, 98765, 1007, 56382, 6478, 53712, 5473.7439, 7410]
key = int(input("Enter customer ID to Search: "))
flag = 0
for i in CustomerId :

    if (key == i):
        flag = 1

if (flag == 1):
    print(f"Customer ID {key} found")

else:
    print(f"Customer ID {key} not found")
