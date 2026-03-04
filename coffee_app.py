class CoffeeApp:

    def __init__(self):

        # store menu and sales

        self.menu = {"Espresso": 2.00, "Latte": 3.50, "Cappuccino": 4.00}

        self.sales = 0

        self.last_order = None # store last order for receipt

    # show coffee menu

    def show_menu(self):

        print("\n--- Coffee Menu ---")

        for coffee, price in self.menu.items():

            print(f"{coffee}: ${price}")

    # take order from user

    def take_order(self):

          self.show_menu()

          choice = input("\nEnter coffee name: ")

          if choice in self.menu:
              
              price = self.menu[choice]

              print(f"{choice} served! ☕")

              self.sales += price

              self.last_order = (choice, price)
        
          else:
              
              print("Sorry, we don't have that coffee.")

        # print receipt for the last order

    def print_receipt(self):
        
            if not self.last_order:
                 
                 print("\n🧾 No order found to print receipt!")

                 return
            
            coffee, price = self.last_order

            print("\n---- RECEIPT ----")

            print(f"Item: {coffee}")

            print(f"Price: ${price}")

            print("------------------")

            print("Thank you for your purchase! ☕")

        # check total sales

    def view_sales(self):
         
            print(f"\nTotal Sales: ${self.sales}")

        # main menu loop

    def run(self):
         
            while True:
                
               print("\n=== Coffee APP Menu ===")

               print("1. Show Menu")

               print("2. Order Coffee")

               print("3. Print Receipt")

               print("4. View Sales")

               print("5. Exit")

               option = input("Choose option: ")

               if option == "1":
                    
                    self.show_menu()

               elif option == "2":
                    
                    self.take_order()

               elif option == "3":
                    
                    self.print_receipt()

               elif option == "4":
                    
                    self.view_sales()

               elif option == "5":
                    
                    print("Goodbye! 👋")

                    break
               
               else: 
                    
                    print("Invalid choice! Please try again.")


# strat the app

app = CoffeeApp()

app.run()


