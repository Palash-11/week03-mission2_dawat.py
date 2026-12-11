groom_side = [
    "Rahim Uncle", "Karim Uncle", "Sumi Aunty",
    "Jamal Brother", "Rahim Uncle", "Nasir Sir",
]
bride_side = [
    "Sumi Aunty", "Nasir Sir", "Ruby Sister",
    "Tanvir", "Ruby Sister",
]

hall = ("Shapla Community Center", 25)  
PRICE_PER_PLATE = 350                  


def find_duplicates(items):
    seen = set()
    duplicates = set()
    for name in items:
        if name in seen:
            duplicates.add(name)
        else:
            seen.add(name)
    return duplicates


def clean(items):
    return sorted(set(items))


def total_guests(cards, per_card=4):
    return cards * per_card


print("Duplicates (groom side):", find_duplicates(groom_side))
print("Duplicates (bride side):", find_duplicates(bride_side))

groom_set = set(clean(groom_side))
bride_set = set(clean(bride_side))

all_invitees = groom_set | bride_set      
shared = groom_set & bride_set           
only_groom = groom_set - bride_set       
only_bride = bride_set - groom_set      

print("\nTotal cards needed:", len(all_invitees))
print("Related to both sides:", sorted(shared))
print("Groom side only:", sorted(only_groom))
print("Bride side only:", sorted(only_bride))

guests = total_guests(len(all_invitees))
hall_name, capacity = hall               
print(f"\nExpected guests: {guests} | Hall: {hall_name} (capacity {capacity})")

if guests > capacity:
    print(f"Over capacity by {guests - capacity} guests!")
else:
    print(f"{capacity - guests} seats will remain empty.")

cost = guests * PRICE_PER_PLATE
print(f"Total food cost: {guests} x Tk {PRICE_PER_PLATE} = Tk {cost}")