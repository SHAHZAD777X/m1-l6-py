med=input("Do you have medical certificate? (y/n):")
att=int(input("Enter your attendance (number only):"))

if med=="y":
    print("you are allowed to attend the exam")
elif med=="n":
    if att>75:
        print("you are allowed to attend exam")
    else:
        print("you cannot attend exam")