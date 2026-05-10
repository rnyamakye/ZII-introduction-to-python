secret_pin = "2345"
MoMo_Balance = 100.00

def MoMo_prompt():
    pin_attempts = 3
    
    user_input_1 = input("1) My Account \nPlease select an option: ")
    
    if user_input_1 == "1":
        user_input_2 = input("\n1) Check Balance \nPlease select an option: ")
        
        if user_input_2 == "1":
          
            while pin_attempts > 0:
                pin_input = input(f"Fee is 0.00. Enter secret pin ({pin_attempts} attempts left): ")
                
                if pin_input == secret_pin:
                    print(f"Pin accepted. Your current balance is {MoMo_Balance}.")
                    return 
                else:
                    pin_attempts -= 1 
                    if pin_attempts > 0:
                        print("Incorrect pin. Please try again.")
            
            print("Too many incorrect attempts. Your account is locked.")
        else:
            print("Invalid selection.")
    else:
        print("Invalid selection.")

MoMo_prompt()