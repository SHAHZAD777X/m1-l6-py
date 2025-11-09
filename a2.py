units=int(input("Enter number of units consumed:"))
if units<50:
    amount=units*2.6
    tax=50

elif units<=100:
    amount=450+(units-50)*3.25
    tax=100

elif units<=200:
    amount=450+600+(units-100)*5.26
    tax=150
else:
    amount=450+600+(units-200)*7.25
    tax=200

total=amount+tax
print("ELECTRICITY BILL=",total,end="$")

