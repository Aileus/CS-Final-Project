import mysql.connector

def connect_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",            
            password="77289874",         
            database="car_showroom"
        )
        return connection
    except mysql.connector. Error as error:
        print("Error connecting to database:", error)
        return None



def add_car():
    print("\n" + "=" * 50)
    print("         ADD NEW CAR")
    print("=" * 50)
    
    try:
        brand = input("Enter Car Brand: ")
        model = input("Enter Car Model: ")
        year = int(input("Enter Manufacturing Year: "))
        price = float(input("Enter Price (in Rs. ): "))
        fuel_type = input("Enter Fuel Type (Petrol/Diesel/Electric/CNG): ")
        stock = int(input("Enter Stock Quantity: "))
        
        conn = connect_database()
        if conn is not None:
            cursor = conn. cursor()
            
            query = """INSERT INTO cars (brand, model, year, price, fuel_type, stock) 
                       VALUES (%s, %s, %s, %s, %s, %s)"""
            values = (brand, model, year, price, fuel_type, stock)
            
            cursor.execute(query, values)
            conn.commit()
            
            print("\n*** Car added successfully! ***")
            print(f"Car ID: {cursor. lastrowid}")
            
            cursor.close()
            conn.close()
            
    except ValueError:
        print("\n*** Error: Please enter valid numeric values!  ***")
    except mysql.connector.Error as error:
        print("\n*** Database Error:", error, "***")



def view_all_cars():
    print("\n" + "=" * 100)
    print("                              ALL CARS IN SHOWROOM")
    print("=" * 100)
    
    try:
        conn = connect_database()
        if conn is not None:
            cursor = conn. cursor()
            
            query = "SELECT * FROM cars ORDER BY brand, model,car_id"
            cursor.execute(query)
            
            cars = cursor.fetchall()
            
            if len(cars) == 0:
                print("\n*** No cars found in database!  ***")
            else:
                print("-" * 100)
                print(f"{'ID':<5} {'Brand':<20} {'Model':<24} {'Year':<6} {'Price (Rs. )':^17} {'Fuel':>12} {'Stock': >8}")
                print("-" * 100)
                
                for car in cars:
                    car_id = car[0]
                    brand = car[1]
                    model = car[2]
                    year = car[3]
                    price = car[4]
                    fuel = car[5]
                    stock = car[6]
                    
                    print(f"{car_id:<5} {brand:<20} {model:<24} {year:<6} {price:>17,.2f} {fuel:>12} {stock:>6}")
                
                print("-" * 100)
                print(f"Total Cars: {len(cars)}")
            
            cursor.close()
            conn.close()
            
    except mysql.connector.Error as error:
        print("\n*** Database Error:", error, "***")
        
        


def search_cars():
    print("\n" + "=" * 50)
    print("         SEARCH CARS")
    print("=" * 50)
    print("1. Search by Brand")
    print("2. Search by Model")
    print("3. Search by Price Range")
    print("4. Search by Fuel Type")
    print("5. Back to Main Menu")
    print("-" * 50)
    
    try:
        choice = int(input("Enter your choice (1-5): "))
        
        conn = connect_database()
        if conn is not None:
            cursor = conn.cursor()
            
            if choice == 1:
                brand = input("Enter Brand Name: ")
                query = "SELECT * FROM cars WHERE brand LIKE %s"
                cursor.execute(query, ("%" + brand + "%",))
            
            elif choice == 2:
                model = input("Enter Model Name: ")
                query = "SELECT * FROM cars WHERE model LIKE %s"
                cursor.execute(query, ("%" + model + "%",))
            
            elif choice == 3:
                min_price = float(input("Enter Minimum Price: "))
                max_price = float(input("Enter Maximum Price: "))
                query = "SELECT * FROM cars WHERE price BETWEEN %s AND %s"
                cursor.execute(query, (min_price, max_price))
            
            elif choice == 4:
                fuel = input("Enter Fuel Type (Petrol/Diesel/Electric/CNG): ")
                query = "SELECT * FROM cars WHERE fuel_type = %s"
                cursor.execute(query, (fuel,))
            
            elif choice == 5:
                return
            
            else:
                print("\n*** Invalid choice! ***")
                return
            
            cars = cursor.fetchall()
            
            if len(cars) == 0:
                print("\n*** No cars found matching your criteria! ***")
            else:
                print("\n" + "-" * 100)
                print(f"{'ID':<5} {'Brand':<12} {'Model':<15} {'Year':<6} {'Price (Rs.)':<15} {'Fuel':<10} {'Stock':<6}")
                print("-" * 100)
                
                for car in cars:
                    print(f"{car[0]:<5} {car[1]:<12} {car[2]:<15} {car[3]:<6} {car[4]:<15.2f} {car[5]:<10} {car[6]:<6}")
                
                print("-" * 100)
                print(f"Cars Found: {len(cars)}")
            
            cursor.close()
            conn.close()
            
    except ValueError:
        print("\n*** Error: Please enter valid values! ***")
    except mysql. connector.Error as error:
        print("\n*** Database Error:", error, "***")




def update_car():
    print("\n" + "=" * 50)
    print("         UPDATE CAR DETAILS")
    print("=" * 50)
    
    try:
        view_all_cars()
        
        car_id = int(input("\nEnter Car ID to update: "))
        
        conn = connect_database()
        if conn is not None:
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM cars WHERE car_id = %s", (car_id,))
            car = cursor.fetchone()
            
            if car is None:
                print("\n*** Car not found! ***")
                cursor.close()
                conn. close()
                return
            
            print("\nCurrent Details:")
            print(f"Brand: {car[1]}, Model: {car[2]}, Year: {car[3]}")
            print(f"Price: Rs. {car[4]}, Fuel: {car[5]}, Stock: {car[6]}")
            
            print("\nWhat do you want to update?  ")
            print("1. Brand")
            print("2. Model")
            print("3. Year")
            print("4. Price")
            print("5.  Fuel Type")
            print("6. Stock")
            print("-" * 50)
            
            field_choice = int(input("Enter your choice (1-6): "))
            
            if field_choice == 1:
                new_value = input("Enter new Brand: ")
                query = "UPDATE cars SET brand = %s WHERE car_id = %s"
            elif field_choice == 2:
                new_value = input("Enter new Model: ")
                query = "UPDATE cars SET model = %s WHERE car_id = %s"
            elif field_choice == 3:
                new_value = int(input("Enter new Year: "))
                query = "UPDATE cars SET year = %s WHERE car_id = %s"
            elif field_choice == 4:
                new_value = float(input("Enter new Price: "))
                query = "UPDATE cars SET price = %s WHERE car_id = %s"
            elif field_choice == 5:
                new_value = input("Enter new Fuel Type: ")
                query = "UPDATE cars SET fuel_type = %s WHERE car_id = %s"
            elif field_choice == 6:
                new_value = int(input("Enter new Stock: "))
                query = "UPDATE cars SET stock = %s WHERE car_id = %s"
            else:
                print("\n*** Invalid choice! ***")
                return
            
            cursor.execute(query, (new_value, car_id))
            conn. commit()
            
            print("\n*** Car details updated successfully! ***")
            
            cursor.close()
            conn.close()
            
    except ValueError:
        print("\n*** Error: Please enter valid values! ***")
    except mysql. connector.Error as error:
        print("\n*** Database Error:", error, "***")




def delete_car():
    
    print("\n" + "=" * 50)
    print("         DELETE CAR")
    print("=" * 50)
    
    try:
        view_all_cars()
        
        car_id = int(input("\nEnter Car ID to delete: "))
        
        conn = connect_database()
        if conn is not None:
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM cars WHERE car_id = %s", (car_id,))
            car = cursor.fetchone()
            
            if car is None:
                print("\n*** Car not found! ***")
                cursor.close()
                conn.close()
                return
            
            print(f"\nCar to delete: {car[1]} {car[2]} ({car[3]})")
            confirm = input("Are you sure?  (yes/no): ")
            
            if confirm.lower() == "yes":
                
                query = "DELETE FROM cars WHERE car_id = %s"
                cursor.execute(query, (car_id,))
                conn.commit()
                print("\n*** Car deleted successfully! ***")
            else:
                print("\n*** Deletion cancelled!  ***")
            
            cursor. close()
            conn.close()
            
    except ValueError:
        print("\n*** Error: Please enter valid Car ID! ***")
    except mysql.connector.Error as error:
        print("\n*** Database Error:", error, "***")




def sell_purchase_car():
    print("\n" + "=" * 50)
    print("         SELL / PURCHASE CAR")
    print("=" * 50)
    print("1. Sell Car (Decrease Stock)")
    print("2.  Purchase Car (Increase Stock)")
    print("3. Back to Main Menu")
    print("-" * 50)
    
    try:
        choice = int(input("Enter your choice (1-3): "))
        
        if choice == 3:
            return
        
        if choice not in [1, 2]:
            print("\n*** Invalid choice!  ***")
            return
        
        view_all_cars()
        
        car_id = int(input("\nEnter Car ID: "))
        quantity = int(input("Enter Quantity: "))
        
        conn = connect_database()
        if conn is not None:
            cursor = conn.cursor()
            
            cursor.execute("SELECT brand, model, stock, price FROM cars WHERE car_id = %s", (car_id,))
            car = cursor.fetchone()
            
            if car is None:
                print("\n*** Car not found! ***")
                cursor.close()
                conn.close()
                return
            
            brand = car[0]
            model = car[1]
            current_stock = car[2]
            price = car[3]
            
            if choice == 1:
                if quantity > current_stock:
                    print(f"\n*** Not enough stock! Available: {current_stock} ***")
                else:
                    new_stock = current_stock - quantity
                    query = "UPDATE cars SET stock = %s WHERE car_id = %s"
                    cursor.execute(query, (new_stock, car_id))
                    conn.commit()
                    
                    total_amount = quantity * float(price)
                    
                    print("\n" + "=" * 50)
                    print("         SALE RECEIPT")
                    print("=" * 50)
                    print(f"Car: {brand} {model}")
                    print(f"Quantity Sold: {quantity}")
                    print(f"Price per Car: Rs. {price:,.2f}")
                    print(f"Total Amount: Rs.  {total_amount:,.2f}")
                    print(f"Remaining Stock: {new_stock}")
                    print("=" * 50)
                    print("*** Sale completed successfully! ***")
            
            elif choice == 2:
                new_stock = current_stock + quantity
                query = "UPDATE cars SET stock = %s WHERE car_id = %s"
                cursor. execute(query, (new_stock, car_id))
                conn.commit()
                
                print("\n" + "=" * 50)
                print("         PURCHASE RECEIPT")
                print("=" * 50)
                print(f"Car: {brand} {model}")
                print(f"Quantity Added: {quantity}")
                print(f"New Stock: {new_stock}")
                print("=" * 50)
                print("*** Purchase recorded successfully! ***")
            
            cursor.close()
            conn. close()
            
    except ValueError:
        print("\n*** Error: Please enter valid values! ***")
    except mysql. connector.Error as error:
        print("\n*** Database Error:", error, "***")



def show_statistics():
    print("\n" + "=" * 50)
    print("             SHOWROOM STATISTICS")
    print("=" * 50)
    
    try:
        conn = connect_database()
        if conn is not None:
            cursor = conn.cursor()
            
            cursor.execute("SELECT COUNT(*) FROM cars")
            total_models = cursor.fetchone()[0]
            
            cursor.execute("SELECT SUM(stock) FROM cars")
            total_stock = cursor.fetchone()[0] or 0
            
            cursor.execute("SELECT SUM(price * stock) FROM cars")
            total_value = cursor.fetchone()[0] or 0
            
            cursor.execute("SELECT COUNT(DISTINCT brand) FROM cars")
            total_brands = cursor.fetchone()[0]
            
            cursor.execute("SELECT brand, model, price FROM cars ORDER BY price DESC LIMIT 1")
            expensive_car = cursor.fetchone()
            
            cursor.execute("SELECT brand, model, price FROM cars ORDER BY price ASC LIMIT 1")
            cheapest_car = cursor.fetchone()
            
            cursor.execute("SELECT fuel_type, COUNT(*) FROM cars GROUP BY fuel_type")
            fuel_stats = cursor.fetchall()
            
            print(f"\nTotal Car Models: {total_models}")
            print(f"Total Brands: {total_brands}")
            print(f"Total Cars in Stock: {total_stock}")
            print(f"Total Inventory Value: Rs. {total_value:,.2f}")
            
            if expensive_car:
                print(f"\nMost Expensive: {expensive_car[0]} {expensive_car[1]} - Rs. {expensive_car[2]:,.2f}")
            if cheapest_car:
                print(f"Cheapest: {cheapest_car[0]} {cheapest_car[1]} - Rs. {cheapest_car[2]:,.2f}")
            
            print("\nCars by Fuel Type:")
            for fuel in fuel_stats:
                print(f"  {fuel[0]}: {fuel[1]} models")
            
            print("=" * 50)
            
            cursor.close()
            conn.close()
            
    except mysql.connector.Error as error:
        print("\n*** Database Error:", error, "***")



def main_menu():
    while True:
        print("\n")
        print("=" * 60)
        print("*" * 60)
        print("*            CAR SHOWROOM MANAGEMENT SYSTEM                *")
        print("*                 Class 12 CBSE Project                    *")
        print("*                    Pratyush Verma                        *")
        print("*" * 60)
        print("=" * 60)
        print("\n                    MAIN MENU\n")
        print("          1. Add New Car")
        print("          2. View All Cars")
        print("          3. Search Cars")
        print("          4.  Update Car Details")
        print("          5. Delete Car")
        print("          6. Sell / Purchase Car")
        print("          7. Show Statistics")
        print("          8. Exit")
        print("\n" + "-" * 60)
        
        try:
            choice = int(input("          Enter your choice (1-8): "))
            
            if choice == 1:
                add_car()
            elif choice == 2:
                view_all_cars()
            elif choice == 3:
                search_cars()
            elif choice == 4:
                update_car()
            elif choice == 5:
                delete_car()
            elif choice == 6:
                sell_purchase_car()
            elif choice == 7:
                show_statistics()
            elif choice == 8:
                print("\n" + "=" * 60)
                print("   Thank you for using Car Showroom Management System!")
                print("                    Goodbye!")
                print("=" * 60 + "\n")
                break
            else:
                print("\n*** Invalid choice! Please enter 1-8 ***")
                
        except ValueError:
            print("\n*** Error: Please enter a number between 1-8 ***")



if __name__ == "__main__":
    main_menu()