List = []
print("Its 6779")
while True :
    print("******Self expanse tracker********")
    print("Enter choice from below option : ")
    print("1.Add expanse ")
    print("2.view expanse")
    print("3.total expanse")
    print("4.Exit")
    choice = int(input("enter choice : "))
    if choice == 1 :
        date = input("enter date : ")
        dis = input("discription : ")
        extra_info = input("Enter extra info : ")
        amount = float(input("enter amount : "))
        new_expanse = {
            "date" : date ,
            "Discription" : dis,
            "amount" : amount ,
            "extra" : extra_info
        }
        List.append(new_expanse)
    elif choice == 2 :
        for item in List :
            print(item["date"])
            print(item["Discription"])
            print(item["amount"])
            print(item["extra"])
    elif choice == 3 :
        total = 0
        for item in List :
            total += item["amount"]
        print("total : " , total)
    elif choice == 4 :
        print("######DONE#######")
        break
    else :
        print("Invalid choice , TRY AGAIN") 

