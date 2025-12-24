sandwich_orders=["pastrami sandwich","chicken sandwich","pastrami sandwich","egg sandwich","chees sandwich"]
finished_sandwiches=[]
print("sorry, the deli has run out of pastrami.\n ")
while"pastrami sandwich" in sandwich_orders:
    sandwich_orders.remove("pastrami sandwich")
while sandwich_orders:
    current_sandwich=sandwich_orders.pop(0)
    print("i made your{current_sandwich}.")
    finished_sandwiches.append(current_sandwich)
print("\nsandwiches made:")
for sandwich in finished_sandwiches:
    print(sandwich)