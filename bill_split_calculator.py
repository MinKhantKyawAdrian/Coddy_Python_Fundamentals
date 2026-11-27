print("Bill Split Calculator")
bill_amount = float(input("Enter bill amount: "))
tip_percentage = float(input("Enter tip percentage: "))
people = int(input("Enter number of people: "))
tip_amount = (tip_percentage / 100) * bill_amount

total = bill_amount + tip_amount

print(f"Total (including tip): ${total}")

per_person = total / people
print(f"Each person pays: ${per_person}")