balance = 5000
borrow_balance = 0
menu = None
a = 500
b = 1000
c = 1500
d = 2000
output1 = """
    dial *123#
    1   2   3
    4   5   6
    7   8   9
    *   0   #
    """
output2 = """
    1. Airtime for yourself
    2. Airtime for friend
    """
output3 = """
    1. Buy Data for yourself
    2. Buy Data for friend
    """
output4 = '''
    1. 1gb ==== 500
    2. 2gb ==== 1000
    3. 3gb ==== 1500
    4. 4gb ==== 2000
    '''
output5 = '''
    1. Borrow Airtime
    2. Borrow Data
    '''
dial = input(output1)
if dial == "*123#:
    while menu != 5:
        print('''
            1. Buy Airtime
            2. Buy Data
            3. Borrow
            4. Check Balance
            5. Quite
            ''')

        menu = int(input("Select from from Menu >>> "))
        
        if menu == 1:
            airtime = int(input(output2))
            if airtime == 1:
                airtime_for_self = int(input("Enter Amount>>> "))
                if airtime_for_self < balance:   
                    balance - airtime_for_self
                    print(f"you bought {airtime_for_self} and your main balance is {balance}")
                else:
                    print("Insufficient Balance")
            elif airtime == 2:
                airtime_for_others = int(input("Enter Amount>>> "))
                if airtime_for_others < balance:
                    balance - airtime_for_others
                    recipient = int(input("Enter Recipient Phone Number>>> "))
                    print(f"You Transfered {airtime_for_others} To {recipient}")
                else:
                    print("Insufficient Balance")
        
        elif menu == 2:
            data = int(input(output3))
            if data == 1:
                data_for_self_select = int(input(output4))
                if data_for_self_select == 1:
                    balance - a
                    print(f"you bought {a} and your main balance is {balance}")
                elif data_for_self_select == 2:
                    balance - b
                    print(f"you bought {b} and your main balance is {balance}")
                elif data_for_self_select ==3:
                    balance - c
                    print(f"you bought {c} and your main balance is {balance}")
                elif data_for_self_select ==4:
                    balance - d
                    print(f"you bought {d} and your main balance is {balance}")
                else:
                    print("Invalid Input")
            elif data == 2:
                data_for_others = int(input("Enter Amount>>> "))
                if data_for_others < balance:
                    balance - data_for_others
                    recipient = int(input("Enter Recipient Phone Number>>> "))
                    print(f"You Transfered {data_for_others} To {recipient}")
                else:
                    print("Insufficient Balance")

        elif menu == 3:
            borrow = int(input(output5))
            if borrow == 1:
                borrow_airtime = int(input("Enter Amount>>> "))
                borrow_airtime + borrow_balance
                print(f"your borrowed {borrow_airtime} your new balance is -{borrow_balance}")
            elif borrow == 2:
                borrow_data = int(input("Enter Amount>>> "))
                borrow_data + borrow_balance
                print(f"your borrowed {borrow_data} your new balance is -{borrow_balance}")
        elif menu == 4:
            print("Your Balance is {balance}")
        
        elif menu == 5:
            print("see you next time")
        else:
            print("Invalid Input")
    else:
        print("select from menu")
else:
    print("Time out, Try again")

