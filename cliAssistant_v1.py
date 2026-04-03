import os
import pandas as pd
from datetime import datetime

LilithSheet = ''
#ZeroSheet = ''


Lilith = pd.read_csv(f"https://docs.google.com/spreadsheets/d/{LilithSheet}/export?format=csv")
#Zero = pd.read_csv(f"")


#df1 = Zero
df3 = Lilith

def clear():
    os.system("cls")

def draw():
    print("----------------------------------")

def space():
    print("\n")

#Zerolog = Zero
Lilithlog = Lilith

menue = True
flogs = True
sheet = False


log1 = "(x)"
log3 = "(x)"

today = datetime.today()

q Format the date as dd/mm/yyyy
#formatted_date = today.strftime("%d/%m/%Y")

#if lilithlog == formatted_date:
#    log3 = "(*)"



while menue:
   




    

    while flogs:

        #Add Weather Monitor
        #Add Checker for Daily Log Completion

        clear()

        print("Tribe Log Menue")
        draw()
        space()
        print("Weather")
        print("Temp: 0 C")
        print(today)
        draw()
        print("Help Menue")
        draw()
        print("Log status complete: (*)")
        space()
        print("Options : ")
        #print("1 : Zero   "+ log1)
        print("3 : Lilith "+ log3)
        
        draw()

        select = input("Select Option: ")

        if select == "1":
            pass
            #flogs = False
            #sheet = True
            #df = df1

        elif select == "2":
            pass

        elif select == "3":
            flogs = False
            sheet = True
            df = df3

        elif select == "q":
            quit()
        
    

        else :
            print("Not a valid Option")

    while sheet:
        pd.set_option('display.max_rows', df.shape[0])
        print(df)

        draw()
        print("Options: ")
        print("0 > back")
        draw()

        option = input("> ")

        if option == "0":
            flogs = True
            sheet = False

  
        
        

