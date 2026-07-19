import random
import csv
import time
import cowsay

def main():
    print("\n===***===***===***===***===***===***===***===")
    print("    Mechanical Machines Digital Factory     ")
    print("===***===***===***===***===***===***===***===\n")
    menu()


def menu():
    options = {
        1 : "View Dashboard",
        2 : "View Inventory",
        3 : "Machines",
        4 : "Start Production",
        5 : "Exit"
      }

    while True:
        for key,value in options.items():
           print(f"{key}. {value}")
        try:
          option=int(input("\nChoose The Option: "))
          if option in options:

             if option==1:
                view_dashboard()

             elif option==2:
                view_inventory()

             elif option==3:
                view_machines()

             elif option==4:
                start_production()

             elif option==5:
                print("\nThank You Visit Again...")
                break
          else:
             print("Please Choose According To The Options Given\n")
             continue
        except ValueError:
          print("Invalid Output Please Re-Enter The Integer\n")
          continue


def view_dashboard():
   print("\n===***===***===***===***===***===***===***===")
   print("             Factory Dashboard               ")
   print("===***===***===***===***===***===***===***===\n")

   materials=0
   machines=0
   idle=0
   try:
      with open("data/inventory.csv","r") as file:
         reader = csv.reader(file)
         next(reader)

         for row in reader:
            materials+=1

      with open("data/machines.csv","r") as file:
         reader = csv.reader(file)
         next(reader)

         for row in reader:
            machines+=1
            if row[1]=="Idle":
               idle+=1

      print(f"Factory Status      : Ready\n")

      print("      Inventory Summary   ")
      print("-" * 30)
      print(f"Materials Available : {materials}\n")

      print("       Machine Summary   ")
      print("-" * 30)
      print(f"Total Machines      : {machines}")
      print(f"Idle Machines       : {idle}")

   except FileNotFoundError:
      print("File not found.")

   print("-" * 30,"\n")
   input("\nPress Enter to return to the menu...\n")


def view_inventory():
   print("\n===***===***===***===***===***===***===***===")
   print("                Inventory                    ")
   print("===***===***===***===***===***===***===***===\n")

   try:
      with open("data/inventory.csv", "r") as file:
         reader = csv.reader(file)
         next(reader)

         print(f"{'Material':<15}{'Quantity':<12}{'Unit'}")
         print("-" * 35)

         for row in reader:
            material, quantity, unit = row
            print(f"{material:<15}{quantity:<12}{unit}")

   except FileNotFoundError:
      print("Inventory file not found.")

   print("-" * 35,"\n")
   input("\nPress Enter to return to the menu...\n")


def view_machines():
   print("\n===***===***===***===***===***===***===***===")
   print("                 Machines                    ")
   print("===***===***===***===***===***===***===***===\n")

   try:
      with open("data/machines.csv", "r") as file:
         reader = csv.reader(file)
         next(reader)

         print(f"{'Machine':<15}{'Status':<12}{'Temperature'}")
         print("-" * 40)

         for row in reader:
            machine, status, temperature = row
            print(f"{machine:<15}{status:<12}{temperature}°C")

   except FileNotFoundError:
      print("Machines file not found.")

   print("-" * 40,"\n")
   input("\nPress Enter to return to the menu...\n")


def start_production():
   print("\n===***===***===***===***===***===***===***===")
   print("             Start Production                  ")
   print("===***===***===***===***===***===***===***===\n")

   products = {
       1: {"name": "Gear", "steel": 5, "aluminum": 2, "copper": 1},
       2: {"name": "Shaft", "steel": 8, "aluminum": 3, "copper": 2},
       3: {"name": "Bolt", "steel": 2, "aluminum": 1, "copper": 0},
       4: {"name": "Nut", "steel": 1, "aluminum": 1, "copper": 0},
       5: {"name": "Bearing Housing", "steel": 12, "aluminum": 4, "copper": 2},
       6: {"name": "Connecting Rod", "steel": 15, "aluminum": 5, "copper": 3},
       7: {"name": "Base Plate", "steel": 20, "aluminum": 8, "copper": 2}
      }

   while True:

      cowsay.tux(">>> Available Products: \n")

      for keys,values in products.items():
         print(f"{keys}. {values['name']}")

      print("8. Custom Product")
      print("9. Back To Menu")

      try:
         choice = int(input("\nChoose The Product: "))

         inventory = {}
         try:
            with open("data/inventory.csv","r") as file:
               reader = csv.reader(file)
               next(reader)

               for Material,Quantity,unit in reader:
                  inventory[Material] = int(Quantity)
         except FileNotFoundError:
            print("Inventory File Not Found.")
            return

         machines = {}
         try:
            with open("data/machines.csv","r") as file:
               reader = csv.reader(file)
               next(reader)

               for Machine,Status,Temperature in reader:
                  machines[Machine]={
                     "Status": Status,
                     "Temperature": int(Temperature)
                  }

         except FileNotFoundError:
            print("Machines File Not Found.")
            return

         if choice in products:
             quantity = int(input("Enter Production Quantity: "))
             if quantity <= 0:
                 print("Quantity must be greater than zero.")
                 continue

             product_name = products[choice]["name"]
             steel = products[choice]["steel"]
             aluminum = products[choice]["aluminum"]
             copper = products[choice]["copper"]

         elif choice == 8:
             product_name = input("Enter Product Name: ")
             steel = int(input("Steel Required in kg: "))
             aluminum = int(input("Aluminum Required in kg: "))
             copper = int(input("Copper Required in kg: "))

             quantity = int(input("Enter Production Quantity: "))

             if quantity <= 0:
                 print("Quantity must be greater than zero.")
                 continue

         elif choice == 9:
             return

         else:
             print("Please Enter The Above Choice Only")
             continue

         steel_needed, aluminum_needed, copper_needed = calculate_materials(
             steel,
             aluminum,
             copper,
             quantity
         )

         print("\n===***===***===***===***===***===***===***===")
         print("             Production Summary               ")
         print("===***===***===***===***===***===***===***===\n")
         print(f"Product            : {product_name}")
         print(f"Quantity           : {quantity}")
         print("\n     Materials Required")
         print("-" * 30)
         print(f"Steel Needed       : {steel_needed} kg")
         print(f"Aluminum Needed    : {aluminum_needed} kg")
         print(f"Copper Needed      : {copper_needed} kg\n")

         if enough_inventory(
             inventory,
             steel_needed,
             aluminum_needed,
             copper_needed
         ):
               cowsay.ghostbusters(">>> Production Started...\n")
               update_inventory(
                   inventory,
                   steel_needed,
                   aluminum_needed,
                   copper_needed
                  )

               with open("data/inventory.csv","w",newline="") as file:
                  writer = csv.writer(file)
                  writer.writerow(["Material", "Quantity", "Unit"])
                  writer.writerow(["Steel", inventory['Steel'], "Kg"])
                  writer.writerow(["Aluminum", inventory['Aluminum'], "Kg"])
                  writer.writerow(["Copper", inventory['Copper'], "Kg"])

               cowsay.turtle(">>> Starting Machines...")

               machine_operation(machines,"Running",50,90,"        Machine Status   ")

               print("\n===***===***===***===***===***===***===***===")
               print("            Production Successful!             ")
               print("===***===***===***===***===***===***===***===\n")
               print(f"Product Produced : {product_name}")
               print(f"Quantity         : {quantity}")

               print("\n     Remaining Inventory    ")
               print("-" * 30)
               print(f"Steel            : {inventory['Steel']} kg")
               print(f"Aluminum         : {inventory['Aluminum']} kg")
               print(f"Copper           : {inventory['Copper']} kg")
               print("-" * 30)

               machine_operation(machines,"Idle",30,45,"       Cooling Machines   ")

               cowsay.milk("\n>>> Production Ended...Thank You")
               break

         else:
            print("\n===***===***===***===***===***===***===***===")
            print("              Production Failed!               ")
            print("===***===***===***===***===***===***===***===\n")
            print(">>> There Is No Sufficient Material.          ")
            print("\n     Available Inventory    ")
            print("-" * 30)
            print(f"Steel Available      : {inventory['Steel']} kg")
            print(f"Aluminum Available   : {inventory['Aluminum']} kg")
            print(f"Copper Available     : {inventory['Copper']} kg")
            print("-" * 30)
            cowsay.daemon("\n>>> Kindly Bring Sufficient Material To Continue...")

            break

      except ValueError:
         print("Please Enter a Valid Integer\n")

   input("\nPress Enter to return to the menu...\n")


def calculate_materials(steel, aluminum, copper, quantity):
    return (
        steel * quantity,
        aluminum * quantity,
        copper * quantity
    )


def enough_inventory(inventory, steel_needed, aluminum_needed, copper_needed):
    return (
        inventory["Steel"] >= steel_needed and
        inventory["Aluminum"] >= aluminum_needed and
        inventory["Copper"] >= copper_needed
    )


def update_inventory(inventory, steel_needed, aluminum_needed, copper_needed):
    inventory["Steel"] -= steel_needed
    inventory["Aluminum"] -= aluminum_needed
    inventory["Copper"] -= copper_needed


def machine_operation(machines, status, low_temp, high_temp, heading):
    print(f"\n{heading}")
    print("-" * 30)

    for machine in machines:
        machines[machine]["Status"] = status
        machines[machine]["Temperature"] = random.randint(low_temp, high_temp)

        print(f"{machine:<12}{machines[machine]['Status']:<10}{machines[machine]['Temperature']}°C")
        time.sleep(1)

    with open("data/machines.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Machine", "Status", "Temperature"])

        for machine in machines:
            writer.writerow([
                machine,
                machines[machine]["Status"],
                machines[machine]["Temperature"]
            ])


if __name__ == "__main__":
    main()
