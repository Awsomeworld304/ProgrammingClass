# Lesson 01 - Full Example

# UTILITY: Clear function to clear the console screen.
import os
def clear():
    os.system('cls' if os.name=='nt' else 'clear')
    pass

clear()

# Username: Status
user_statuses:dict = {
    "JustAnotherUser": "Loving life",
    "SigmaQueen69": "Be a diva!"
}

def record_status(username:str, status:str = ""):
    user_statuses.update({username: status})
    pass

def get_user_list() -> list[str]:
    users:list[str] = []
    users = list(user_statuses.keys())
    return users

# Display active users.
def show_user_list():
    clear()
    print("--- Active Users ---\n")

    users:list = get_user_list()

    for i in range(len(users)):
        print(users[i])
        pass

    print("\n")
    input("Press any key to go back")
    pass

def get_user_status():
    clear()
    print("--- User Status ---\n")

    username:str = input("Username: ")
    
    print(username + " said " + user_statuses.get(username, "nothing yet!"))

    print("\n")
    input("Press any key to go back")
    pass

def set_user_status():
    clear()
    print("--- Edit User Status ---\n")
    username:str = input("Username: ")

    clear()
    print("--- Edit User Status ---\n")
    print(username + " said " + user_statuses.get(username, "nothing yet!") + "\n")

    user_statuses[username] = input("New status: ")

    clear()
    print("--- Edit User Status ---\n")
    print(username + " said " + user_statuses.get(username, "nothing yet!") + "\n")

    print("\n")
    input("Press any key to go back")
    pass

# Main program loop
try:
    while True:
        clear()

        # Initialize the current_action variable to keep track of selected menu option.
        # Scope: This variable does not exist outside of this loop.
        current_action:int = -1

        print("--- User Status Board ---\n\nWelcome!\nChoose an option below:")
        print("1) Search for User")
        print("2) Set User Status")
        print("3) Show User List")

        # Prevent a program crash if a user enters an invalid input.
        try:
            # Get the intented option, converting it into an integer.
            current_action = int(input("Your choice: "))
            pass
        # Since we are in another try, we need to add an exception for the Ctrl+C here too.
        except KeyboardInterrupt:
            clear()
            print("--- User Status Board ---\n\nGoodbye!")
            exit()
            pass

        except:
            # Catch invalid input error.
            clear()
            print("--- User Status Board ---\n")
            print("Not a valid choice!")
            input("Press any key to go back")
            pass
        
        
        match current_action:
            case 1: get_user_status()
            case 2: set_user_status()
            case 3: show_user_list()
        pass
    pass
except KeyboardInterrupt:
    clear()
    print("--- User Status Board ---\n\nGoodbye!")
    pass