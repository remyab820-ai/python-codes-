numbers = [1,1,0,1,1,1,0,1]
current_streak = 0
max_streak = 0
for num in numbers :
    if num == 1:
        current_streak = current_streak + 1
        if current_streak > max_streak :
            max_streak = current_streak 
    else: 
        current_streak = 0
print("maximum consecutive ones;", max_streak)
numbers = [0,5,0,3,8,0,2]
write = 0
for read in range (len(numbers)):
    if numbers[read] != 0:
        numbers[write] = numbers[read]
        write = write + 1
while write < len(numbers):
    numbers[write] = 0
    write = write + 1# ATM cash disapenser
print("=== ATM cash disapenser===\n")
total_100 = total_50 = total_20 = total_10 = total_5 = total_1 = 0
customer_served = 0
total_dispensed = 0
serving = True
while serving:                                     #outer while -- one customer per loop 
    name = input("enter customer name:")
    amount = int(input(f"hello{name}!enter withdrawl amount: "))
    if amount<= 0 :
        print("invalid amount. please enter a positive number.\n")
        continue

    print(f"\ndispensing{amount} units for {name}:")
    remaining = amount
    idx = 1
    while idx<= 6 :
        if idx   == 1   :   value = 100
        elif idx == 2 : value = 50
        elif idx == 3 : value = 20
        elif idx == 4 : value = 10
        elif idx == 5 : value = 5 
        else : value = 1
        count = remaining // value
        if count > 0:
            print(f"{count} x {value}- unit note(s) = {count* value}")
            remaining -= count*value
            if value == 100: total_100 += count
            elif value == 50: total_50 += count
            elif value == 20: total_20 += count
            elif value == 10: total_10 += count
            elif value == 5: total_5 += count
            else: total_10 += count
        idx += 1
        customer_served += 1
        total_dispensed += amount
        print(f"transaction complete , {name}!\n")
        for slot in range(1, 7):                        # outer for -- one denomination per loop
            if slot == 1: value, total = 100, total_100
            elif slot == 2: value, total = 50, total_50
            elif slot == 3: value, total = 20, total_20
            elif slot == 4: value, total = 10, total_10
            elif slot == 5: value, total = 5, total_5
            else: value, total = 1, total_1
            if total > 0: 
                print(f" {value}- unit notes dispensed : {total}", end="")
                for note in range(total):            #inner for .... one symbol per note
                    print("=", end="")
                print()
        print(f"\ncustomer served :{customer_served}")
        print(f"\ntotsl dispensed : {total_dispensed}units ")
        print("ATM session closed. goodbye!")
        print("list after moving zeros:", numbers)


