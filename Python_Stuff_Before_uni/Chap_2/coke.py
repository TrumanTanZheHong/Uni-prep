amount = 50 
print("Amount Due: 50")
inserted = int(input("Insert Coin: "))
while inserted != 0:
    if inserted in [25, 10, 5]:
        amount -= inserted
    else:        
        print("Invalid Coin")
    if amount > 0:
        print(f"Amount Due: {amount}")
    else: 
        print(f"Change Owed: {-amount}")
        break
    inserted = int(input("Insert Coin: "))






#amount = int(input("Amount Due: 50"))
#print("Insert Coin: ")

#while amount > 0:
#    payment = int(input("Insert Coin: "))
#    if payment in [25, 10, 5]:
#        amount = amount - payment
#    else:        
#        print("Invalid Coin")

#print(f"Change Owed: {-amount}")