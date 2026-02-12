def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    if len(args) < 2:
        return "Please provide both name and phone."
    name, phone = args
    if name in contacts:
        return f"Contact '{name}' already exists. Use 'change' to update."
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    if len(args) < 2:
        return "Please provide both name and phone."
    name, phone = args
    if name not in contacts:
        return f"Contact '{name}' does not exist. Use 'add' to create."
    contacts[name] = phone
    return "Contact updated."

def show_phone(args, contacts):
    if not args:
        return "You need to provide a name."

    name = args[0].strip()
    return contacts.get(name, f"No contact found with name '{name}'.")

def show_all(contacts):
    if not contacts:
        return "No contacts yet."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())

def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        if not user_input.strip():
            continue

        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
