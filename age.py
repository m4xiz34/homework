try:
    age = int(input("Enter your age here to determine if you're able to pass: "))
    if age%2 == 0:
        print("Hey you're age is an even number! That's cool :)")
        print("Anyways...")
    if age > 18:
        print("You may enter!")
    else:
        print("You can't... sorry :(")
        
except ValueError:
    print("HEY. Remember to use numbers only... None of those fancy stuff >:(")
    
finally:
    print("Have a nice day!")
