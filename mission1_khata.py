ERROR_MSG = "Amount must be greater than 0"


def add_due(ledger, name, amount):
    if amount <= 0:
        return ERROR_MSG
    ledger[name] = ledger.get(name, 0) + amount


def pay(ledger, name, amount=None):
    if name not in ledger:
        return "No due found under this name"
    if amount is None:
        amount = ledger[name]
    if amount <= 0:
        return ERROR_MSG

    due = ledger[name]
    if amount >= due:
        del ledger[name]
        return amount - due
    ledger[name] = due - amount
    return 0


def total_due(ledger):
    return sum(ledger.values())


def top_debtor(ledger):
    if not ledger:
        return None
    name = max(ledger, key=ledger.get)
    return (name, ledger[name])


def report(ledger):
    print("Grocery Due Ledger")
    print("-" * 28)
    for name, amount in ledger.items():
        print(f"{name:<12} : {amount} Taka")
    print("-" * 28)
    print(f"{'Total':<12} : {total_due(ledger)} Taka")


if __name__ == "__main__":
    ledger = {}

    add_due(ledger, "Rahim", 500)
    add_due(ledger, "Karim", 1200)
    add_due(ledger, "Rahim", 300)
    add_due(ledger, "Sumi", 450)
    print("1. Ledger:", ledger, "| Total due:", total_due(ledger), "| Top debtor:", top_debtor(ledger))

    print("2. Karim change:", pay(ledger, "Karim", 700), "| Karim's due:", ledger.get("Karim", 0))

    print("3. Sumi change:", pay(ledger, "Sumi"), "| Sumi still in ledger?:", "Sumi" in ledger)

    print("4. Rahim change:", pay(ledger, "Rahim", 1000), "| Rahim still in ledger?:", "Rahim" in ledger)

    print("5. Ledger now:", ledger, "| Total due: Tk " + str(total_due(ledger)))

    print("6. Jamal:", pay(ledger, "Jamal", 100))

    print("7. Rahim -50:", add_due(ledger, "Rahim", -50))

    print()
    report(ledger)