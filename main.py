"""GROUP 2: LOST AND FOUND - A ready-made beginner OOP example.
Only two classes. Data is stored in found_items.txt.
"""


class FoundItem:
    """An object describing ONE found item."""

    def __init__(self, item_id, name, location, description,
                 status="Unclaimed", collected_by="-"):
        self.item_id = item_id
        self.name = name
        self.location = location
        self.description = description
        self.status = status
        self.collected_by = collected_by

    def display(self):
        print(f"{self.item_id} | {self.name} | {self.location} | "
              f"{self.description} | {self.status} | Collected by: {self.collected_by}")

    def claim(self, collector):
        if self.status == "Claimed":
            print("This item has already been claimed.")
            return False
        self.status = "Claimed"
        self.collected_by = collector
        return True


class LostFoundSystem:
    """Keeps many FoundItem objects in one list."""

    def __init__(self):
        self.items = []
        self.load_items()

    def load_items(self):
        try:
            with open("found_items.txt", "r", encoding="utf-8") as file:
                for line in file:
                    parts = line.strip().split("|")
                    if len(parts) == 6:
                        # Both status and collector name come back from the file.
                        item = FoundItem(parts[0], parts[1], parts[2],
                                         parts[3], parts[4], parts[5])
                        self.items.append(item)
        except FileNotFoundError:
            pass

    def save_items(self):
        with open("found_items.txt", "w", encoding="utf-8") as file:
            for item in self.items:
                file.write(f"{item.item_id}|{item.name}|{item.location}|"
                           f"{item.description}|{item.status}|{item.collected_by}\n")

    def ask_text(self, prompt):
        while True:
            value = input(prompt).strip()
            if value and "|" not in value:
                return value
            print("Please enter some text without |.")

    def find_item(self, item_id):
        for item in self.items:
            if item.item_id.upper() == item_id.upper():
                return item
        return None

    def register_item(self):
        name = self.ask_text("Item name: ")
        location = self.ask_text("Found location: ")
        description = self.ask_text("Description: ")
        item_id = f"F{len(self.items) + 1:03d}"
        self.items.append(FoundItem(item_id, name, location, description))
        self.save_items()
        print(f"Saved item {item_id} as Unclaimed.")

    def view_items(self):
        if not self.items:
            print("No items found.")
        for item in self.items:
            item.display()
        print(f"Total Found Items: {len(self.items)}")

    def search_items(self):
        query = self.ask_text("Enter item ID or part of item name: ").lower()
        found = False
        for item in self.items:
            if query in item.name.lower() or query == item.item_id.lower():
                item.display()
                found = True
        if not found:
            print("No matching item found.")

    def claim_item(self):
        item = self.find_item(self.ask_text("Item ID to claim: "))
        if item is None:
            print("Item not found.")
        elif item.status == "Claimed":
            print("This item has already been claimed.")
        else:
            collector = self.ask_text("Collected by (name): ")
            if input("Confirm claim? (Y/N): ").strip().upper() == "Y":
                if item.claim(collector):
                    self.save_items()
                    print("Item claimed; collector saved.")
                    print(f"---COLLECTION RECEIPT---")
                    print(f"Item ID: {item.item_id}")
                    print(f"Item Name: {item.name}")
                    print(f"Collected by: {item.collected_by}")
                    print(f"Status: {item.status}\n-------------------------")
            else:
                print("Cancelled.")

    def view_by_status(self, status):
        count = 0
        for item in self.items:
            if item.status == status:
                item.display()
                count +=1
        if count == 0:
            print(f"No {status.lower()} items.")
        else:
            print(f"Total {status} items: {count}")

    def start(self):
        while True:
            print("\n=== CAMPUS LOST AND FOUND ===")
            print("1. Register found item\n2. View all\n3. Search")
            print("4. Claim item\n5. View unclaimed\n6. View claimed\n7. Exit")
            choice = input("Choose 1-7: ").strip()
            if choice == "1":
                self.register_item()
            elif choice == "2":
                self.view_items()
            elif choice == "3":
                self.search_items()
            elif choice == "4":
                self.claim_item()
            elif choice == "5":
                self.view_by_status("Unclaimed")
            elif choice == "6":
                self.view_by_status("Claimed")
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid menu choice.")


system = LostFoundSystem()
system.start()
