# bank account 
# deposit money
# withdraw money 
# details
# update details 
# delete the account


import json
import random
import string
from pathlib import Path


class Bank:
    database = ' data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print(" no such file exists")


    except Exception as err:
        print(f" an exception occur as {err}")


    @classmethod
    def __update(cls):
        with open(Bank.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __accountgenerate(cls):
        aplha = random.choices(string.ascii_letters , k =3)
        num = random.choices(string.digits , k=3)
        spchar = random.choices("!@#$%^&*()_+}{|~}",k = 1)
        id = aplha + num + spchar
        random.shuffle(id)
        return "".join(id)
 
    

    def Createaccount(self):
        info = {
            "name" : input(" Tell your Name :-  "),
            "age"  : int(input(" Tell your age :-  ")),
            "email": input("Tell your Email :-  "),
            "pin"  : int(input(" Tell your 4 num pin :- ")),
            "accountNO." : Bank.__accountgenerate(),
            "balance" : 0

        }

        if info["age"] < 18 or len(str(info['pin'])) != 4 :
            print(" soory you cannot create your account ")
        else:
            print(" Account has been created successfuly ")
            for i in info:
                print(f" { i} : {info[i]}")
            print(" please note down your number")

            Bank.data.append(info)

            Bank.__update()


    def depositmoney(self):
        accnumber = input("please tell your account number : -   ")
        pin = int(input( " please tell your pin : - ") )

        userdata = [ i for i in Bank.data if i['accountNO.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print(" Soory no data found")
        else:
            amount = int(input(" How much do you want to deposit :- "))
            if amount > 10000 or amount  < 0 :
                print(" Soory the amount is too much to deposit , you can deposit below 10000 and above 0")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print(" amonunt depsoit successfuly ....")


    def withdrawmoney(self):
        accnumber = input("please tell your account number : - ")
        pin = int(input( " please tell your pin : -") )

        userdata = [ i for i in Bank.data if i['accountNO.'] == accnumber and i['pin'] == pin]
        if userdata == False:
            print(" Soory no data found")

        else:
            amount = int(input(" How much do you want to withdraw : -"))

            if userdata[0]['balance'] < amount :
                print(" Soory you dont have that amount of money")

            else:
                
                userdata[0]['balance'] -= amount
                Bank.__update()
                print(" amonunt withdrew successfuly ....")


    def showdetails(self):
        accnumber = input("please tell your account number : - ")
        pin = int(input( " please tell your pin : -") )

        userdata = [ i for i in Bank.data if i['accountNO.'] == accnumber and i['pin'] == pin]
        print(" yor informtaion is  : - \n\n\n")
        for i in userdata[0]:
            print(f" { i}  : {userdata[0][i]}")


    def updatedetails(self):
        accnumber = input("please tell your account number : - ")
        pin = int(input( " please tell your pin : -") )
        userdata = [ i for i in Bank.data if i['accountNO.'] == accnumber and i['pin'] == pin]
       
        if userdata == False:
            print(" yore data is not founf")

        else:
            print(" you cant chnage the age and account number , balance")
            print(" fill the detail for chnage or press enter to leave the same")

            newdata ={
                "name" : input("please tell new name or press enter for using same :    "),
                "email": input("please tell your new email or enter for using same :    "),
                "pin": input(" please tell new pin or enter for using same :    ")
            }

            if newdata["name"] ==  "":
                newdata["name"] = userdata[0]['name']  
            if newdata["email"] ==  "":
                newdata["email"] = userdata[0]['email']
            if newdata["pin"] ==  "":
                newdata["pin"] = userdata[0]['pin']

            newdata['age'] = userdata[0]['age']
            
            newdata['accountNO.'] = userdata[0]['accountNO.']
            newdata['balance'] = userdata[0]['balance']

            if type(newdata['pin'])  == str :
                newdata['pin'] = int(newdata['pin']) 

            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
            else:
                userdata[0][i] = newdata[i]

            Bank.__update()
            print(" details updated successfuly")

    def deleteuser(self):

        accnumber = input("please tell your account number : - ")
        pin = int(input( " please tell your pin : -   ") )
        userdata = [ i for i in Bank.data if i['accountNO.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("  no such data is exists ")
        else:
            check = input(" press y if you wanted to delete or presss n ")
            if check == 'n' or check == " N ":
                print(" bypass ")
            else:
                 index = Bank.data.index(userdata[0])
                 Bank.data.pop(index)
                 print(" account deleted successfully ")
                 Bank.__update()


            

user = Bank()


print(" press 1 for creating an account")
print(" press 2 for depositing the money in the bank ")
print(" press 3 for withdrawing money in the bank ")
print(" press 4 for details")
print(" press 5 for updating the details")
print(" press 6 for deleting the account")

check = int(input(" tell your response : -    "))

if check == 1:
    user.Createaccount()

if check  == 2:
    user.depositmoney()

if check == 3 :
    user.withdrawmoney()

if check == 4 :
    user.showdetails()

if check == 5:
    user.updatedetails()

if check == 6:
    user.deleteuser()
