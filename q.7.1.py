pay_list = ['product bnana','product pls3','product rede']

def add_to_list():
    name_pay = input("What do you want add ?? ")
    if name_pay.strip() :
        print("add the item ")
    elif len(name_pay) <= 3 :
        print("Item must be at least 3 characters long")
    elif 'product' not in name_pay.lower() :
        print("Enter the *product* befor the name of item")
    else :
        pay_list.append(name_pay)
        print("Add is Done")

def show_list():
    for i in pay_list:
        print(i)

def delete_from_list():
    name_del = input("What do you want delete ?? ")
    if name_del in pay_list :
        pay_list.remove(name_del)
        print("Delete is Done")
            
    else:
        print("item not found please enter item is in list to delete")


while True:
    print(" 1 : Add ")
    print(" 2 : Show ")
    print(" 3 : Delete ")
    print(" 4 : Exit ")
    opra = int(input("What do you want to do ?? "))
    if opra == 1 :
        add_to_list()
    elif opra == 2 :
        show_list()
    elif opra == 3 :
        delete_from_list()
    else:
        print("Thank you :) ")
        break