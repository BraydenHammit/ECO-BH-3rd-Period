# Challenge Two: The Shop Menu


def shop_buy(inventoryMoney, stockList):
    keepShopping = "y"
    
    while (keepShopping !=  "n" and keepShopping != "N"):
        print("--- Items for Sale ---")
        i = 1
        for item  in stockList:
            print(str(i) + ". " + item[0] + " - $" + item[1])
            i += 1
        
        choice = input("Enter the number of the item you want to buy:")
        
        if (choice >= 1 and choice <= len(stockList)):
            selectedItem = stockList[choice]
            itemName = selectedItem[0]
            itemPrice = selectedItem[1]
            
            if (inventoryMoney >= itemPrice):
                inventoryMoney = inventoryMoney - itemPrice
                
#               // Extract 3 characters starting at the 10th letter (1-based)
#               IF (SUBSTRING(itemName, 10, 3) = "Enh") {
#                   inventoryPick ← "good"
#               }
#               ELSE IF (SUBSTRING(itemName, 10, 3) = "Gre") {
#                   inventoryPick ← "better"
#               }
#               ELSE IF (SUBSTRING(itemName, 10, 3) = "Sup") {
#                   inventoryPick ← "best"
#               }
#               
#               REMOVE(stockList, choice)
                print("You bought the " + itemName + "!")

            else: 
                print("You can't afford that!")
            
        
        else: 
            print("Sorry, we don't have that.")
        

        keepShopping = input("Keep shopping? Y/N")
    
    
    return inventoryMoney