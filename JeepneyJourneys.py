# CONSTANTS (fixed values)
PRICE_FUEL_PER_LITER = 65.00
FUEL_EFFICIENCY = 5.0
TARGET_DAY_EARNINGS =  1500.00

# GLOBAL VARIABLES
trip_history = []
trip_id_counter = 0
total_daily_net = 0.0

# FUNCTION DEFINITION
def create_new_trip(route_name, gross_earnings, fuel_cost, net_earnings):
    new_trip = {
        'trip_id': trip_id_counter,
        'route': route_name,
        'gross': gross_earnings,
        'fuel_cost': fuel_cost,
        'net': net_earnings
    }
    trip_history.append(new_trip)

# FUNCTION FOR SINGLE TRIP DATA
def display_trip_summary(trip_data):
    print("-" * 70) 
    print(f"TRIP ID: {trip_data['trip_id']} | Route: {trip_data['route']}")
    print(f"  Gross: ₱{trip_data['gross']:.2f} | "
          f"Fuel Cost: ₱{trip_data['fuel_cost']:.2f} | "
          f"Net Earnings: ₱{trip_data['net']:.2f}")
    print("-" * 70)

# MAIN LOOP
# Options of services for the User 
while True:
    print("*** Jeepney Journeys Daily Tracker ***")
    print("Welcome, Driver! What would you like to do?")
    print("1. Start New Trip") 
    print("2. View Daily Summary")
    print("3. Adjust Expenses (Fuel/Fees)")
    print("4. Exit Program")
    
    choice = input("Enter your choice (1-4): ").strip()
    
    # START OF TRIP (OPTION 1)
    if choice == '1':
        # Auto-increment trip id
        trip_id_counter += 1
        trip_id = trip_id_counter

        print(f"--- Starting Trip #{trip_id} ---")
        # Route Name
        route_name = input("Enter Route Name: ")
        # Starting Odometer
        starting_odometer = float(input("Enter Starting Odometer (km): "))

        # Starting Fuel Level (0–100 validation)
        while True:
            starting_fuel_level = float(input("Enter Starting Fuel Level(%): "))
            if 0 <= starting_fuel_level <= 100:
                break
            else:
                print("[ERROR] Fuel level must be between 0 and 100 only. Please try again.\n")
        
        # Final System Message
        print(f"[SYSTEM]: Trip #{trip_id} ({route_name}) is now active.")

        # GATHER END - TRIP DATA
        ending_odometer = float(input("Ending Odometer (km): "))

         # Validate that starting odometer is not higher than ending
        if starting_odometer > ending_odometer:
            print("Invalid input! Starting odometer cannot be higher than ending odometer. Please restart the trip.")
            continue

        total_passengers = int(input("Total Passenger Count: "))
        average_fare = float(input("Average Fare Collected (per passenger): ₱"))
        dispatch_fee = float(input("Dispatch Fee: ₱"))

        # Validate Ending Fuel Level (0-100%)
        while True:
            try:
                ending_fuel_level = float(input("Ending Fuel Level (%): "))
                if 0 <= ending_fuel_level <= 100:
                    break
                else:
                    print("Invalid input! Fuel level must be between 0% and 100%. Please try again.")
            except ValueError:
                print("Invalid input! Please enter a numeric value for fuel level.")

        # FORMULAS
        distance_travelled = ending_odometer - starting_odometer
        fuel_consumed_liters = distance_travelled / FUEL_EFFICIENCY
        fuel_cost = fuel_consumed_liters * PRICE_FUEL_PER_LITER
        gross_earnings = total_passengers * average_fare
        net_earnings = gross_earnings - fuel_cost - dispatch_fee

        # RESULTS IN DICTIONARY 
        trip_record = {
            "trip_id": trip_id,
            "route_name": route_name,
            "starting_odometer": starting_odometer,
            "ending_odometer": ending_odometer,
            "distance_travelled_km": round(distance_travelled, 2),
            "fuel_consumed_liters": round(fuel_consumed_liters, 3),
            "fuel_cost": round(fuel_cost, 2),
            "total_passengers": total_passengers,
            "average_fare": round(average_fare, 2),
            "gross_earnings": round(gross_earnings, 2),
            "dispatch_fee": round(dispatch_fee, 2),
            "net_earnings": round(net_earnings, 2),
            "starting_fuel_level_percent": starting_fuel_level,
            "ending_fuel_level_percent": ending_fuel_level
        }

        # PRINTING THE TALLY
        print(f"\n--- End Trip #{trip_id} Tally ---")
        print(f"Distance Travelled: {trip_record['distance_travelled_km']} km") 
        print(f"Fuel Consumed (Est.): {trip_record['fuel_consumed_liters']} liters")
        print(f"Fuel Cost for Trip: ₱{trip_record['fuel_cost']:.2f}")
        print(f"Gross Earnings (Fares): ₱{trip_record['gross_earnings']:.2f}") 
        print(f"Net Trip Earnings: ₱{trip_record['net_earnings']:.2f}")
       
        # FUEL ALERTS
        if ending_fuel_level <= 15:
            print("[ALERT]: Low Fuel Warning! Please refill soon.")
        elif ending_fuel_level <= 30:
            print("[NOTICE]: Fuel running low, plan ahead.")
        else:
            print("[STATUS]: Fuel level is sufficient.")

        # DISCOUNT FOR PASSENGERS
        # Ask if a 20% discount applies
        discount = input("Was a 20% discount applied to any passengers? (y/n): ").strip().lower()
        if discount == 'y':
            num_disc = int(input("Enter Number of Discounted Passengers: "))
            gross_earnings = (total_passengers - num_disc) * average_fare + num_disc * (average_fare * 0.8)  # Calculate gross: full fare for non-discounted + 80% fare for discounted
            net_earnings = gross_earnings - fuel_cost - dispatch_fee  # Net: gross earnings minus fuel and dispatch costs
            print(f"Recalculated Gross: ₱{gross_earnings:.2f}, Net: ₱{net_earnings:.2f}")
        else:
            print("No discounts applied.")

        # INCENTIVE CHECK
        # Add current trip's net earnings to the running daily total                                                                                    
        total_daily_net += net_earnings
        if total_daily_net >= TARGET_DAY_EARNINGS:
            print(f"[STATUS]: Incentive Target Met (Total Net: ₱{total_daily_net:.2f} / Target: ₱{TARGET_DAY_EARNINGS:.2f})")
        else:
            print(f"[STATUS]: Incentive Target Not Yet Met (Total Net: ₱{total_daily_net:.2f} / Target: ₱{TARGET_DAY_EARNINGS:.2f})")
       
        # STORE DATA
        # Store trip details in the list as a dictionary record
        create_new_trip(route_name, gross_earnings, fuel_cost, net_earnings)

        print("\n")  

    # FOR OPTION 2: SUMMARIZATION OF TRIPS
    elif choice == '2':
        if not trip_history:
            print("No trips recorded.")
            print("\n")
            
            continue
        print("\n*** Daily Trip History ***")
        print("----------------------------------------------------------------------")

        total_net = 0.0
        for trip in trip_history:
            display_trip_summary(trip) 
            total_net += trip['net']

        # SUMMARY
        print("*** END OF DAY SUMMARY ***")
        print(f"TOTAL DAILY NET EARNINGS: ₱{total_net:.2f}")

        print("\n")  

    # FOR OPTION 3: ADJUST EXPENSES (FUEL / FEES)
    elif choice == '3':
      print("\n--- Adjust Expenses ---")
      print("1. Update Fuel Price per Liter") 
      print("2. Add Miscellaneous Expense") 
      print("3. Add Income or Pay Debt")  
      sub_choice = input("Enter sub-choice (1-3): ").strip()
     
      if sub_choice == '1': # Adjusting the price of fuel based on market
          new_price = float(input("Enter new fuel price per liter: "))
          PRICE_FUEL_PER_LITER = new_price
          print(f"Fuel price updated to ₱{PRICE_FUEL_PER_LITER:.2f} per liter.")
          print()
      elif sub_choice == '2': # Adding an amount that was used to miscellaneous expenses
          expense = float(input("Enter miscellaneous expense amount to deduct: "))
          total_daily_net -= expense
          print(f"Deducted ₱{expense:.2f} from total net earnings. New total: ₱{total_daily_net:.2f}")
          print()
      elif sub_choice == '3':  # Add income to reduce debt
          income = float(input("Enter income amount to add (e.g., to pay debt): "))
          total_daily_net += income
          print(f"Added ₱{income:.2f} to total net earnings. New total: ₱{total_daily_net:.2f}")
          print()
      else: # If the user didn't choose between 1-3
          print("Invalid sub-choice.")
          print ()

      print("\n")  

    # FOR OPTION 4
    elif choice == '4':
        print("Exiting program. Thank You!")
        break
    
    # IF CHOICE IS NEITHER FROM 1-4
    else:
        print("Invalid choice. Please enter 1-4.")

        print("\n")  
