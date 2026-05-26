import os
import json

class Record:
    def __init__(self, name: str, amount: int, category: str):
        self.name = name
        self.amount = amount
        self.category = category

    def to_dict(self):
        return {
            "name": self.name,
            "amount": self.amount,
            "category": self.category
        }

    @staticmethod
    def from_dict(data):
        return Record(
            name=data["name"],
            amount=int(data["amount"]),
            category=data["category"]
        )

class RecordManager:
    def __init__(self, filename="records.json"):
        self.filename = filename
        self.records = []
        self.load()

    def add_record(self, record: Record):
        self.records.append(record)

    def save(self):
        try:
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump([r.to_dict() for r in self.records], f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error saving file: {e}")

    def load(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.records = [Record.from_dict(item) for item in data]
            except Exception as e:
                print(f"Error loading file: {e}")
                self.records = []
        else:
            self.records = []

    def get_total(self):
        return sum(r.amount for r in self.records)

    def get_category_totals(self):
        category_totals = {}
        for r in self.records:
            category_totals[r.category] = category_totals.get(r.category, 0) + r.amount
        return category_totals

    def show(self):
        for r in self.records:
            print(f"{r.name} / {r.amount} / {r.category}")


def parse_input(s: str):
    try:
        parts = s.split('/')
        if len(parts) < 3:
            return None
        name = parts[0].strip()
        amount = int(parts[1].strip())
        category = parts[2].strip()
        return Record(name, amount, category)
    except Exception as e:
        print(f"Input error: {e}")
        return None

def main():
    manager = RecordManager()
    print("Welcome to System v0.2 (Refined)")
    while True:
        try:
            cmd = input("> ")
            if cmd == "exit":
                manager.save()
                print("Total Spend:", manager.get_total())
                print("Categories:", manager.get_category_totals())
                break
            elif cmd.startswith("add "):
                raw_data = cmd[4:]
                record = parse_input(raw_data)
                if record:
                    manager.add_record(record)
                    print("Added.")
                else:
                    print("Error: Invalid input.")
            elif cmd == "show":
                manager.show()
        except Exception as e:
            print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
