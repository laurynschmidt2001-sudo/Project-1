"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}

# Set the player's starting room.
current_room = "Great Hall"

# Loop until the player enters 'exit'
while current_room != "exit":
    print(f"\nYou are in the {current_room}.")
    command = (
        input("Enter a command (e.g., 'go south' or 'exit'): ").strip().lower()
    )

    if command == "exit":
        current_room = "exit"
        print("Exiting the game. Goodbye!")
    elif command.startswith("go "):
        parts = command.split()
        if len(parts) == 2 and parts[1] in rooms[current_room]:
            current_room = rooms[current_room][parts[1]]
            print(f"You moved to the {current_room}.")
        elif len(parts) == 2:
            print(f"You can't go {parts[1]} from the {current_room}.")
        else:
            print(
                "Invalid move command. Please enter a valid movement command or 'exit'."
            )
    else:
        print(
            "Invalid command. Enter a direction to move (e.g., 'go north') or 'exit'."
        )
