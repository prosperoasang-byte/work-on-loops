sandwhich_orders=["tunna sandwich","chicken sandwhich","ham sandwhich"]
finished_sandwhiches=[]
while sandwhich_orders:
    current_sandwhich=sandwhich_orders.pop(0)
    print("i made your {current_sandwhich}.")
    finished_sandwhiches.append(current_sandwhich)
print("\\nsandwhiches made:")
for sandwich in finished_sandwhiches:
    print(sandwich)


