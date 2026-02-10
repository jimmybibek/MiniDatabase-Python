import sys
from error_file import Stringnotfound


def injectdata(index): #1
    name = input("\nenter your name :")
    age = input("enter age :")
    ph_no =(input("Enetr your ph no :")) 
    email= input("Enter your email :")
    group=input("Enter the group :")

    with open("database.txt", "a+") as f:
        a = str(index) + " , " + name.lower() + " , " + age +" , " + ph_no +" , "+ email.lower() +" , "+ group.lower() +"\n"
        f.write(a)
    index += 1

    print("Data entry successfully...👍👍👍")
    return index


def scarch_by_name(name): #2
    raised_flag=True
    with open("database.txt",'r+') as f:
        content= f.readlines()
        prt=True
        for line in content:
            data=line
            data=data.strip()
            data=data.lower()
            if name.lower() in data:
                if prt:
                    print(f"\nHere is the all data with '{name}' 👇👇👇")
                    prt=False
                raised_flag=False
                print(data)

    if raised_flag:
        raise Stringnotfound(f"Can't found '{name}' in the database😔😔😔!!!!")      
     
def exact_scarch(name,ph_no,group): #3
    raised_flag=True
    with open("database.txt",'r+') as f:
        content= f.readlines()
        for line in content:
            data=line
            data=data.strip()
            data=data.lower()
            if name in data and ph_no in data and group.lower() in data:
                raised_flag=False
                print("\n\nHere is your exact data👇👇👇")
                print(line)

    if raised_flag:
        raise Stringnotfound(f"😔😔😔 _can't found in the database!!! \n'{name}' with phone number:'{ph_no}',and group:'{group}' !!!!") 
         


def update_data(name,ph_no,group,what): #4
    
    if what.lower()=="name":
        newname=input("Enter the new name:")
        with open("database.txt",'r+') as f:
            content= f.readlines()
            for index in range(len(content)):
                if name in content[index] and ph_no in content[index]:
                    item=content[index].strip().split(",")
                    item[1] = " " + newname + " "
                    new_str=",".join(item)+"\n"
                    content[index]=new_str
                    break
                

        with open("database.txt","w") as f:
            f.writelines(content)

        print("\n!!!successfully 'name' updated👍👍👍...\n")             

    elif what.lower()=="age":
        newage=input("Enter the new age:")
        with open("database.txt",'r+') as f:
            content= f.readlines()
            for index in range(len(content)):
                if name in content[index] and ph_no in content[index]:
                    item=content[index].strip().split(",")
                    item[2] = " " + newage + " "
                    new_str=",".join(item)+"\n"
                    content[index]=new_str
                    break
                

        with open("database.txt","w") as f:
            f.writelines(content)

        print("\n!!!successfully 'age' updated👍👍👍...\n")    

            
    elif what.lower()=="phone no":
        newphno=input("Enter the new phone no:")
        with open("database.txt",'r+') as f:
            content= f.readlines()
            for index in range(len(content)):
                if name in content[index] and ph_no in content[index]:
                    item=content[index].strip().split(",")
                    item[3] = " " + newphno + " "
                    new_str=",".join(item)+"\n"
                    content[index]=new_str
                    break
                

        with open("database.txt","w") as f:
            f.writelines(content)

        print("\n!!!successfully 'phone no' updated👍👍👍...\n")    


    elif what.lower()=="email id":
        newmail=input("Enter the new email id:")
        with open("database.txt",'r+') as f:
            content= f.readlines()
            for index in range(len(content)):
                if name in content[index] and ph_no in content[index]:
                    item=content[index].strip().split(",")
                    item[4] = " " + newmail + " "
                    new_str=",".join(item)+"\n"
                    content[index]=new_str
                    break
                

        with open("database.txt","w") as f:
            f.writelines(content)

        print("\n!!!successfully 'email id' updated👍👍👍...\n")


    elif what.lower()=="group":
        newgroup=input("Enter the new email id:")
        with open("database.txt",'r+') as f:
            content= f.readlines()
            for index in range(len(content)):
                if name in content[index] and ph_no in content[index]:
                    item=content[index].strip().split(",")
                    item[5] = " " + newgroup + " "
                    new_str=",".join(item)+"\n"
                    content[index]=new_str
                    break
                

        with open("database.txt","w") as f:
            f.writelines(content)

        print("\n!!!successfully 'group' updated 👍👍👍...\n")

def delete_data(name,phno): #5
    raised_flag=True
    with open("database.txt","r+") as f:
        content=f.readlines()
        for index in range(len(content)):
            if name in content[index] and phno in content[index]:
                raised_flag=False
                content.pop(index)
                break
    
    if raised_flag:
        raise Stringnotfound(f"'{name}','{phno}' do not exist the database!!!!") 
    
    with open("database.txt","w") as file:
        file.writelines(content) 

    print("\nData deleted successfully👍👍👍...\n")    



# main part 
index=0
while(True):

    print(
    "\nEnter 0 for exit."
    "\nEnter 1 for data entry."
    "\nEnter 2 for search by name."
    "\nEnter 3 for searching the exact member."
    "\nEnter 4 to update the database."
    "\nEnter 5 to delete any data.\n"
    )

    num=int(input("Enter any number [0 to 5] to perform any task:"))

    print("\n")

    if num==1: # data entry
        index=injectdata(index)

    elif num==2: # scarch by name 
        name=input("\nEnter the name you want to scarch:")
        try:
            scarch_by_name(name) 
        except Stringnotfound as e:
            print(f"Error occured: {e}")


    elif num==3: # scarch exact member
        name=input("Enter the name you want to scarch:")
        phno=input("Enter his/her phone no:")
        group=input("Enter his/her group:")

        try:
            exact_scarch(name,phno,group) 
        except Stringnotfound as e:
            print(f"Error occured:\n{e}")

    elif num==4: # update the database
        name=input("Enter the name you want to update:")
        ph_no=input("Enter his/her phone number:")
        group=input("Enter his/her group:")
        try:
            print("\n")
            exact_scarch(name,ph_no,group)
        except Stringnotfound as e:
            print(f"\nError occured:\n{e}")
            sys.exit("Loged out!!!")

        yes=input("\nDo you want to update this data[y/n]:")
        print("\n")

        if yes.lower()=="y":    
            lst=["name","age","phone no","email id","group"]
            print(lst)
            what=input("What do you want to update from this above list:")
            if what.lower() in lst:
                update_data(name,ph_no,group,what) 
            else:
                print(f"you can only update...\n{lst}\n...these attributes!!!") 
        elif yes.lower()=="n":
            sys.exit("\nT...Thank you.successfully loged out....")
        else:
            print("Wrong entry!!! Try again.....")


    elif num==5: # delete any data
        name=input("\nEnter the name you want to delete:")
        phno=input("Enter his/her phone no:")
        try:
            delete_data(name,phno) 
        except Stringnotfound as e:
            print(f"Error occured😔:\n{e}")  


    elif num==0: # exit
        sys.exit("\nTask completed successfully.\nLoged out successfully.... come again😀") 
    else:
        print("\ninvalid entry. Try again!!!")       
    