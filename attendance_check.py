import pymongo
con = pymongo.MongoClient("mongodb://localhost:27017")
bank = con["atm"]
customer =bank ["server"]
for i in range (3):
    name = input("enter the name")
    account = int(input ("enter the account number"))
    pin= int (input ("enter the pin "))
    balance = int(input ("enter the balance"))
    customer.insert_one({"cname":name,"account":account,"pin":pin,"balance":balance})
    print("customer data insert successfully")
    


    
