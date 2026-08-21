#Alex Calhoun


#Dictionary of areas
area = {
    "The Leviathan": {"north": "Shipwreck Cove"},
    "Shipwreck Cove": {"north": "Abandoned Dock", "south": "The Leviathan", "east": "Witch's Tower", "west": "Buried Graveyard"},
    "Witch's Tower": {"west": "Shipwreck Cove", "north": "Forbidden Lagoon"},
    "Forbidden Lagoon": {"south": "Witch's Tower", "west": "Abandoned Dock"},
    "Abandoned Dock": {"west": "Siren's Song", "south": "Shipwreck Cove"},
    "Siren's Song": {"south": "Buried Graveyard", "east": "Abandoned Dock"},
    "Buried Graveyard": {"north": "Siren's Song", "west": "Hollow's End", "east": "Shipwreck Cove"},
    "Hollow's End": {} #Final room
}

#Dictionary of items
items = {
    "The Leviathan": None, #Start room, no item
    "Shipwreck Cove": "Compass",
    "Witch's Tower": "Grimoire Page",
    "Forbidden Lagoon": "Coral Dagger",
    "Abandoned Dock": "Ship's Bell",
    "Siren's Song": "Haunted Tankard",
    "Buried Graveyard": "Wraith Bone Charm",
    "Hollow's End": None #Boss room, no item
}

#Game introduction
print("Welcome to Deadman's Claim!")


current_area = "The Leviathan"
inventory = []
visited = set()

#Main game loop
while current_area != "exit":
    print(f"\nYou are in {current_area}.")  #Display current area

    #Check to see if player has been to the area before
    if current_area not in visited:
        print("You look around. It's your first time here.")
        visited.add(current_area)
    else:
        print("~Things feel familiar~")
    #Show item in current area (if any and not collected)
    item_here = items.get(current_area)
    if item_here and item_here not in inventory:
        print(f"You see a {item_here} here.")

        #Shows the player's current inventory
        print("\nInventory:")
        if inventory:
            for item in inventory:
                print(f"- {item}")
        else:
            print("Your inventory is empty.")


        while True:  # Keep asking until valid input
            take = input(f"Do you want to pick up the {item_here}? (yes/no): ").strip().lower()
            if take == "yes":
                inventory.append(item_here)
                print(f"You picked up the {item_here}.")
                break  # Exit question loop
            elif take == "no":
                print(f"You left the {item_here} behind.")
                break  # Exit question loop
            else:
                print("Please enter 'yes' or 'no'.")

    #Hollow's End exception - end of game
    if current_area == "Hollow's End":
        print("\n Captain Barton steps out from the mist, sword drawn...")
        required_items = ["Compass", "Grimoire Page", "Coral Dagger", "Ship's Bell", "Haunted Tankard",
                          "Wraith Bone Charm"]

        if all(item in inventory for item in required_items):
            print(
                "You wield all the sacred relics of the sea. Captain Barton shrieks and dissolves into mist. You win!")
        else:
            print("You lack the power to defeat Captain Barton. He strikes you down. Game Over.")
        break  #End the game

    move = input("Enter a direction (north, south, east, west) or 'exit' to quit: ").strip().lower()

    #See if the player wants to exit
    if move == "exit":
        current_area = "exit"
        print("Thanks for playing!")
    #Check if direction is valid from current room
    elif move in area[current_area]:
        #Move to new room
        current_area = area[current_area][move]
    else:
        #Invalid command
        print("You can't go that way. Enter a valid direction or 'exit'.")