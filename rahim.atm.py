##pin = int(input("enter the number:"))
##account = int(input("enter the number:"))
##import pymongo
##con = pymongo.MongoClient("mongodb://localhost:27017")
##bank = con["atm"]
##customer = bank["server"]
##for i in customer.find({"pin":pin,"account":account }):
##    print("available balance",i["balance"])
##    break
##else:
##    print("invalid pin and account number")

name = input("enter the name:")
count =int(input("enter the count:"))
types = input("enter the type:")
import pymongo
con = pymongo.MongoClient("mongodb://localhost:27017")
db=con["booking"]
col=db["cinema"]
for i in col.find({"name":name,"type":types}):
    if  i ["count"]>=count:
        print("ticket booked succesfully")
        print(count*i ["price"] )
        available_ticket=i["count"]-count        
        col.update_one({"name":name,"type":types},{"$set":{"count":available_ticket}})
        break
else:
        print("this movie is currently not AVAILABLE")







