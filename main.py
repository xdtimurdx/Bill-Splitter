while True:
    try:

        billtotal = float(input("Whats the total?"))
        break
    except ValueError:
        print("Error: Please enter a valid number.")

while True:
    try:
        people = int(input("How many people?"))
        if people <= 0:
            print("Error: must be at least 1 person.")
            continue
        break
    except ValueError:
        print("Error: please enter a whole number.")

pay = billtotal / people

print (f"{pay:.2f}") 
