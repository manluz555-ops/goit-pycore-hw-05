# assistant_bot.py

def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return "Enter user name."
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Not enough arguments. Try again."
    return inner

@input_error
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

@input_error
def change_contact(args, contacts):
    name, phone = args
    if name not in contacts:
        raise KeyError
    contacts[name] = phone
    return "Contact updated."

@input_error
def get_phone(args, contacts):
    name = args[0]
    return f"{name}: {contacts[name]}"

@input_error
def show_all(args, contacts):
    if not contacts:
        return "No contacts found."
    return "\n".join([f"{name}: {phone}" for name, phone in contacts.items()])

def main():
    contacts = {}
    print("Welcome to your assistant bot! 🧙‍♀️ Type 'exit' to quit.")

    while True:
        command_input = input("Enter a command: ").strip().lower()
        if command_input == "exit":
            print("Goodbye!")
            break

        args_input = input("Enter the argument for the command: ").strip().split()
        command = command_input
        args = args_input

        if command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(get_phone(args, contacts))
        elif command == "all":
            print(show_all(args, contacts))
        else:
            print("Unknown command. Try: add, change, phone, all, exit.")

if __name__ == "__main__":
    main()
