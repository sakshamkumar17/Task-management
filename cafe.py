def order():
    menu = {"Pizza": 100, "Pasta": 60, "Burger": 80, "Coffee": 40, "Cold-Drink": 40 }
    menu_lower = {item.lower(): price for item, price in menu.items()}
    bill = 0
    print("Welcome to our restuarent.\nMenu:-\nPizza - Rs.100\nPasta - Rs.60\nBurger - Rs.80\nCoffee - Rs.40\nCold-Drink - Rs.40")

    first_order = input("Enter your order: ").lower()
    if first_order in menu_lower:
        print(f"Your order of {first_order} is added")
        bill += menu_lower[first_order] 
    else:
        print("This item is not available yet") 
        
      
    while True:

        ques = input("Do You want anything else? yes/no: ").lower()
        if ques == "yes":
            more_order = input("Please enter your order: ").lower()
            if more_order in menu_lower:
                print(f"Your order of {more_order} is added")
                bill += menu_lower[more_order]
            else:
                print("This item is not available yet")
             
            print(f"Your bill as per now is Rs.{bill}")     
        elif ques == "no":
            print(f"Your total bill is Rs.{bill}")
            print("Enjoy your meal, Thankyou!")
            break          
        
         
order()    