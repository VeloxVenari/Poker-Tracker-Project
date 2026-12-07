"""
Poker Bank Roll and Session Tracker
Records poker sessions and calculates bankroll history.

Notes: 
Removed statistics for simplicity.

Author: Austin Morris
Date: 12/06/2026
"""

import csv
#getNumbers was a solution to having users add "$" in their bank or buy-ins/cash-outs, it also stopped letters from crashing the program.
def getNumber(prompt):
    while True:
        try:
            return float(input(prompt).replace("$", ""))
        except ValueError:
            print("Please Enter Numbers Only.")

#below is the recording of the session, Date and location have no parameters and can take any value, Buyin, cashout, and hoursplayed are locked to numerical values with
#a loop to validate choice no just go back to main menu. See line 20 "get numbers" thats what validates the numbers only so they dont reset.
def recordSession():
    date = input("Enter session date (MM/DD/YYYY): ")
    location = input("Enter Session Location: ")
    buyIn = getNumber("Enter Buy-In Ammount: ")
    cashOut = getNumber("Enter Cash-out Ammount: ")
    hoursPlayed = getNumber("Enter Hours Played: ")
    sessionProfit = cashOut - buyIn
#stops zero hours and negative hours.
    if hoursPlayed <= 0:
        print("Please Enter more than 0 Hours")
        return
    hourlyRate = sessionProfit / hoursPlayed
    print(f"Your hourly rate for this session is ${hourlyRate:.2f}")
    with open("sessions.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, location, buyIn, cashOut, hoursPlayed, sessionProfit, hourlyRate])

#below is session history, with formatting so it shows the session with a better format. 
#csv seemed simpler compared to json, and txt wasnt as native to python.
def viewSessionHistory():
    try:
        with open("sessions.csv", "r") as file:
            reader = csv.reader(file)
            sessions = list(reader)
    except FileNotFoundError:
        print("No Sessions Recorded yet.")
        return
    if not sessions:
        print("No Sessions Recorded Yet")
        return
#took a lot of googling to figure out enumerate but it seems to make loops simpler? or at least when indexing i think.  
    for number, row in enumerate(sessions, start=1):
        print(f"\nSession #{number}")
        print(f"Date: {row[0]}")
        print(f"Location: {row[1]}")
        print(f"Buy-in: ${float(row[2]):.2f}")
        print(f"Cash-out: ${float(row[3]):.2f}")
        print(f"Hours played: {row[4]}")
        print(f"Profit: ${float(row[5]):.2f}")
        print(f"Hourly rate: ${float(row[6]):.2f}")
    editChoice = input("Enter Session Number to Edit, or 0 to Return to the Main Menu.\n ")
    if editChoice == "0":
        return
#Below is validating the choice for editing a session.
    try:
        sessionIndex = int(editChoice) - 1
    except ValueError:
        print("Please Enter a Valid Session Number.")
        return

    if sessionIndex < 0 or sessionIndex >= len(sessions):
        print("Session Does Not Exist.")
        return
    selectedSession = sessions[sessionIndex]
    
    date = input(f"Enter New Date({selectedSession[0]}): ")
    if date == "":
        date = selectedSession[0]
    
    location = input(f"Enter New Location ({selectedSession[1]}): ")
    if location == "":
        location = selectedSession[1]
    
    buyIn = input(f"Enter New Buy In Ammount ({selectedSession[2]}): ")
    if buyIn == "":
        buyIn = selectedSession[2]
    
    cashOut = input(f"Enter New Cash Out Ammount ({selectedSession[3]}): ")
    if cashOut == "":
        cashOut = selectedSession[3]

    hoursPlayed = input(f"Enter New Time ({selectedSession[4]}): ")
    if hoursPlayed == "":
        hoursPlayed = selectedSession[4]
    try:
        buyIn = float(buyIn.replace("$", ""))
        cashOut = float(cashOut.replace("$", ""))
        hoursPlayed = float(hoursPlayed)
    except ValueError:
        print("Please Enter Numbers Only.")
        return

    if hoursPlayed <= 0:
        print("Please Enter more than 0 Hours.")
        return

#I was going to make a function for this part but i thought it would be easier just to do it here.
#recalcs profits and hr/$ when editing a session.
#not a bad idea to go back and write the function in the future, especially if i expand on functionality.
    sessionProfit = cashOut - buyIn
    hourlyRate = sessionProfit / hoursPlayed
    selectedSession[0] = date
    selectedSession[1] = location
    selectedSession[2] = buyIn
    selectedSession[3] = cashOut
    selectedSession[4] = hoursPlayed
    selectedSession[5] = sessionProfit
    selectedSession[6] = hourlyRate
    with open("sessions.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(sessions)

    print("Session Saved")


#checks to see if there are any files saved for the bankroll history, 132 checks to see if the file has anything saved or if its empty.
def viewBankrollHistory():
    bankRoll = 0
    try:
        with open("sessions.csv", "r") as file:
            reader = csv.reader(file)
            sessions = list(reader)
    except FileNotFoundError:
        print("No Sessions recorded yet")
        return
    if not sessions:
        print("No Sessions Recorded Yet")
        return
#this was annoying. Float was used to pick a column and convert it, then add to the running bank roll, then format it so it looks good. Might need to add a safeguard
#for empty cells? i think since bankroll starts at zero tho it should be okay.
    for row in sessions:
        bankRoll += float(row[5])
        print(f"Date {row[0]} | Bankroll: ${bankRoll:.2f}")


#removed stats for simplicity.
def main():
    choice = ""

    while choice != "4":
        print("===== POKER BANKROLL TRACKER =====")
        print("1. Record Session")
        print("2. View Session History")
        print("3. View Bankroll")
        print("4. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            recordSession()
        elif choice == "2":
            viewSessionHistory()
        elif choice == "3":
            viewBankrollHistory()
        elif choice == "4":
            print("Exiting Tracker")
        else:
            print("Invalid Choice")



main()