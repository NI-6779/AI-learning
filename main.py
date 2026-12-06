List = []
while True :
    print("******Self expanse tracker********")
    print("enter choice from below option : ")
    print("1.Add expanse ")
    print("2.view expanse")
    print("3.total expanse")
    print("4.Exit")
    choice = int(input("enter choice : "))
    if choice == 1 :
        date = input("enter date : ")
        dis = input("discription : ")
        amount = float(input("enter amount : "))
        new_expanse = {
            "date" : date ,
            "Discription" : dis,
            "amount" : amount
        }
        List.append(new_expanse)
    elif choice == 2 :
        for item in List :
            print(item["date"])
            print(item["Discription"])
            print(item["amount"])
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

