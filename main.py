import os
import json

arg = []

active_user = ""

users_file = "./Drive/Users/users.json"
with open(users_file, "r") as f:
    users = json.load(f)

while True:
    print("Available users:\n")
    print("\n".join([user["username"] for user in users]) + "\n")
    active_user = input("User: ")
    drive_path = f"./Drive/Users/{active_user}/"
    if os.path.exists(drive_path):
        os.system('cls' if os.name == 'nt' else 'clear')
        break
    else:
        print("User not found. Please try again.")

while True:
    arg = input(f"{active_user} $ ").split()

    # System commands
    if arg[0] == "quit":
        break
    elif arg[0] == "say":
        print(" ".join(arg[1:]))
    elif arg[0] == "about":
        with open("./Drive/OS/info/about.txt", "r") as f:
            print(f.read())
    elif arg[0] == "help":
        with open("./Drive/OS/info/help.txt", "r") as f:
            print(f.read())
    if arg[0] == "clear":
        os.system('cls' if os.name == 'nt' else 'clear')
        

    
    # OS commands
    if arg[0] == "os":
        if arg[1] == "changelog":
            if arg[2] == "list":
                print("\n".join(os.listdir("./Drive/OS/changelogs/")))
            elif arg[2] == "all":
                for filename in os.listdir("./Drive/OS/changelogs/"):
                    print(f"--- {filename} ---")
                    with open(f"./Drive/OS/changelogs/{filename}", "r") as f:
                        print(f.read())
                    print()
            else:
                with open(f"./Drive/OS/changelogs/{arg[2]}", "r") as f:
                    print(f.read())
        



    # File explorer commands
    if arg[0] == "file":
        if arg[1] == "list":
            try:
                files = [f for f in os.listdir(drive_path + " ".join(arg[2:])) if not f.startswith('.')]
                print("\n".join(files))
            except Exception as e:
                print(f"Error: Directory not found.")

        elif arg[1] == "open":
            with open(f"{drive_path + arg[2]}", "r") as f:
                print(f.read())
        elif arg[1] == "new":
            with open(f"{drive_path + arg[2]}", "w") as f:
                f.write(input())
        elif arg[1] == "delete":
            os.remove(f"{drive_path + arg[2]}")
        elif arg[1] == "name":
            os.rename(f"{drive_path + arg[2]}", f"{drive_path + arg[3]}")
        elif arg[1] == "clone":
            with open(f"{drive_path + arg[2]}", "r") as f:
                content = f.read()
            with open(f"{drive_path + arg[3]}", "w") as f:
                f.write(content)
        elif arg[1] == "edit":
            with open(f"{drive_path + arg[2]}", "w") as f:
                f.write(input())
        else:
            print(f"Error: file does not have command '{arg[1]}'.")



    # Users commands
    if arg[0] == "user":
        users_file = "./Drive/Users/users.json"

        with open(users_file, "r") as f:
            users = json.load(f)

        if arg[1] == "list":
            print("\n".join([user["username"] for user in users]))
        elif arg[1] == "switch":
            drive_path = f"./Drive/Users/{arg[2]}/"
            active_user = arg[2]
            os.system('cls' if os.name == 'nt' else 'clear')
        elif arg[1] == "new":
            new_user = {
                "username": arg[2],
                "role": "user"
            }
            users.append(new_user)
            with open(users_file, "w") as f:
                json.dump(users, f)
            os.makedirs(f"./Drive/Users/{arg[2]}", exist_ok=True)

        elif arg[1] == "delete":
            user_role = None
            for user in users:
                if user["username"] == arg[2]:
                    user_role = user.get("role")
                    break
            users = [user for user in users if user["username"] != arg[2]]

            if user_role != "admin":
                with open(users_file, "w") as f:
                    json.dump(users, f)
                os.rmdir(f"./Drive/Users/{arg[2]}/")
            else:
                print("Cannot delete an admin user.")
        elif arg[1] == "role":
            for user in users:
                if user["username"] == arg[2]:
                    user["role"] = arg[3]
                    break
            with open(users_file, "w") as f:
                json.dump(users, f)
        elif arg[1] == "rename":
            for user in users:
                if user["username"] == arg[2]:
                    user["username"] = arg[3]
                    break
            with open(users_file, "w") as f:
                json.dump(users, f)
            os.rename(f"./Drive/Users/{arg[2]}/", f"./Drive/Users/{arg[3]}/")

                    
