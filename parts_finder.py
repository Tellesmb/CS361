PARTS = [
    {
        "name": "Front brake pad set",
        "part_number": "BP-4471",
        "category": "brakes",
        "material": "Ceramic",
        "compatibility": "2016-2020 Honda Civic",
        "price": 54.99,
    },
    {
        "name": "Rear brake rotor",
        "part_number": "BR-2290",
        "category": "brakes",
        "material": "Vented cast iron",
        "compatibility": "2016-2020 Honda Civic",
        "price": 38.49,
    },
    {
        "name": "Synthetic motor oil 5W-30",
        "part_number": "MO-1002",
        "category": "motor oil",
        "material": "Full synthetic",
        "compatibility": "Most gasoline engines",
        "price": 29.99,
    },
    {
        "name": "Cabin air filter",
        "part_number": "AC-7731",
        "category": "accessories",
        "material": "Activated carbon",
        "compatibility": "2014-2022 Honda Civic",
        "price": 14.99,
    },
    {
        "name": "12V car battery",
        "part_number": "EL-9090",
        "category": "electrical",
        "material": "AGM",
        "compatibility": "Most compact sedans",
        "price": 129.99,
    },
]

PROMOTIONS = [
    "SALE: 15% off motor oil this week only.",
    "NEW: Free shipping on orders over $50.",
]

CATEGORIES = sorted(set(part["category"] for part in PARTS))

def welcome():
    print('=' * 50)
    print(' PARTSHUB - Auto Parts Finder')
    print('=' * 50)
    print("Type 'help' at any time to see what you can do")
    print()

def help():
    print("\nAvailable commands:")
    print(" Promotions  - view current deals")
    print(" search      - search for parts by category or keyword")
    print(" menu        - return to this main menu")
    print(" back        - go back to the previous step")
    print(" exit        - quit the program")
    print()

def promotions():
    print("\n--- Promotions ---")
    for promo in PROMOTIONS:
        print(f" * {promo}")
    print()

def show_results(results):
    print(f"\n--- {len(results)} result(s) found ---")
    for i, part in enumerate(results, start=1):
        print(f" [{i}] {part['name']} (Part #{part['part_number']}) ${part['price']:.2f}")
    print("Type a number to view full details, or 'back' to search again.\n")

def show_detail(part):
    print("\n--- Part Detail ---")
    print(f" Name: {part['name']}")
    print(f" Part number: {part['part_number']}")
    print(f" Material: {part['material']}")
    print(f" Compatibility: {part['compatibility']}")
    print(f" Price: {part['price']}")
    print()

def search_parts(query):
    query = query.strip().lower()
    if query in ("", "all"):
        return PARTS

    matches = []
    for part in PARTS:
        if query in part["category"].lower() or query in part["name"].lower():
            matches.append(part)
    return matches

def search_flow():
    print(f"\nAvailable categories: {', '.join(CATEGORIES)}")

    print("Tip: leave this blank or type 'all' to search every category")
    print(" Narrowing to one category will hide results from the others.")
    query = input("Search by category or keyword: ")

    if query.strip().lower() == "back":
        welcome()
        help()
        return

    results = search_parts(query)
    if not results:
        print("No results found. Try 'all' to see everything.\n")
        return

    show_results(results)
    detail_flow(results)

def detail_flow(results):
    while True:
        choice = input("> ")
        if choice.strip().lower() == "back":
            show_results(results)
            continue
        if choice.strip().lower() in ("menu", "exit"):
            main_loop(choice.strip().lower())
            return
        if choice.isdigit() and 1 <= int(choice) <= len(results):
            show_detail(results[int(choice) - 1])
            print("Type 'back' to return to results, or 'menu' for the main menu.\n")
        else:
            print("Invalid choice. Type result number, 'back', or 'menu'.")

def main_loop(command):
    command = command.strip().lower()
    if command == "help":
        help()
    elif command == "promotions":
        promotions()
    elif command == "search":
        search_flow()
    elif command in ("menu", "back"):
        welcome()
        help()
    elif command == "exit":
        print("Goodbye!")
        raise SystemExit
    else:
        print("Invalid command. Type 'help' to see available commands.\n")

def main():
    welcome()
    help()
    while True:
        command = input("> ")
        main_loop(command)

if __name__ == "__main__":
    main()
