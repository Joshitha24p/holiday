print ("===========================")
print ("Welcome to holiday planner!")
print ("===========================")

print ("Step 1: Pick with holiday type you want.")
print ("1-Beach vacation")
print ("2- Mountain vacation")
choice=int(input("Enter 1 or 2:")) 

if choice==1:
    print ("Step 2: pick your beach vacation activity")
    print ("1=Swimming")
    print ("2=Creating a sand castle.")
    beach_type=int(input("Enter 1 or 2:"))
    if beach_type==1:
        print ("You picked = Swimming")
        print ("Best time: mornings or noon")
        print ("Remember: carry sunscreen, water, and a towel.")
    elif beach_type==2:
        print ("You picked = Creating a sand castle")
        print ("Best time: Afternoon")
        print ("Remember: carry sunscreen, bucket, and a spade.")
    else:
        print ("Invalid, please choose only 1 or 2")
elif choice==2:
    print ("Step 2: pick your mountain vacation activity")
    print ("1=hiking")
    print ("2=camping")
    mountain_type=int(input("Enter 1 or 2:"))
    if mountain_type==1:
        print ("You picked = hiking")
        print ("Best for: exploring trails")
        print ("Remember: wear comfortable shoes, and use proper hiking gear if on a long trail.")
    elif mountain_type==2:
        print ("You picked = camping")
        print ("Best for: being out in nature.")
        print ("Remember: Bring a tent, flashlight, and other important camping gear.")
    else:
        print ("Invalid, please pick only 1 or 2")
else:
    print ("Invalid choice, please enter 1 for beach vacation or 2 for mountan vacation.")
print ("=================================")
print ("Enjoy your holiday vacation!")
print ("=================================")