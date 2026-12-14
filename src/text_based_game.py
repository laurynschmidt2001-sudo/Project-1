"""Project Two starter for the student's text-based adventure game."""

# Lauryn Schmidt 12 December 2026


def show_instructions():
    """Print the main menu and available commands."""
    print("Mouse Escape Text Adventure Game")
    print("Collect all 6 items to distract Mr. Kitty, or get caught and lose!")
    print("Move commands: go south, go north, go east, go west")
    print("Add to Inventory: get 'item name'")


def show_status(current_room, inventory, rooms):
    """Display the player's current room, inventory, and item in the room."""
    print(f"\nYou are in the {current_room}")
    print(f"Inventory: {inventory}")

    # Display the item in the current room if one is present
    if "item" in rooms[current_room]:
        print(f"You see a {rooms[current_room]['item']}")

    print("----------------------")


def main():
    """Run the main gameplay loop for Mouse Escape."""
    rooms = {
        "Mousehole": {"East": "Kitchen", "South": "Livingroom"},
        "Kitchen": {
            "West": "Mousehole",
            "South": "Hallway",
            "East": "Sunroom",
            "item": "Yarn Ball",
        },
        "Livingroom": {
            "North": "Mousehole",
            "East": "Hallway",
            "South": "Office",
            "item": "Laser Pointer",
        },
        "Hallway": {
            "North": "Kitchen",
            "West": "Livingroom",
            "East": "Bedroom",
            "South": "Bathroom",
            "item": "Bell",
        },
        "Bedroom": {"West": "Hallway", "North": "Sunroom", "item": "Catnip"},
        "Bathroom": {"West": "Office", "North": "Hallway", "item": "Scrunchie"},
        "Office": {
            "East": "Bathroom",
            "North": "Livingroom",
            "item": "Feather Wand",
        },
        "Sunroom": {
            "South": "Bedroom",
            "West": "Kitchen",
            "villain": "Mr. Kitty",
        },
    }

    current_room = "Mousehole"
    inventory = []
    show_instructions()

    while current_room != "Sunroom":
        show_status(current_room, inventory, rooms)
        command = input("Enter your move: ").strip()

        # Handle movement commands
        if command.lower().startswith("go "):
            direction = command[3:].strip().title()
            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
            else:
                print("You can't go that way!")

        # Handle item collection commands
        elif command.lower().startswith("get "):
            item_name = command[4:].strip().title()
            if (
                "item" in rooms[current_room]
                and rooms[current_room]["item"] == item_name
            ):
                inventory.append(item_name)
                del rooms[current_room]["item"]
                print(f"{item_name} retrieved!")
            else:
                print(f"Can't get {item_name}!")

        # Handle invalid commands
        else:
            print("Invalid command! Try 'go north' or 'get Yarn Ball'.")

    # End-of-game win/loss check upon entering the Sunroom
    if len(inventory) == 6:
        print(
            "You sneak in the Sunroom with all 6 items and distract Mr. Kitty!"
        )
        print("You slip outside to freedom! YOU WIN!")
        print("Thanks for playing Mouse Escape!")
    else:
        print("Mr. Kitty spots you before you have all 6 items... NOM NOM!")
        print("GAME OVER!")
        print("Thanks for playing Mouse Escape!")


if __name__ == "__main__":
    main()
