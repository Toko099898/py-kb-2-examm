def add_hall(halls):
    name = input("Залдын аты: ").strip()
    if not name:
        print("Ката: Залдын аты бош болбошу керек!")
        return
    try:
        rows = int(input("Катарлардын саны: "))
        seats_per_row = int(input("Ар бир катардагы орундардын саны: "))
        if rows <= 0 or seats_per_row <= 0:
            print("Ката: Сандар 0дөн чоң болушу керек!")
            return
    except ValueError:
        print("Ката: Сан жазыңыз!")
        return

    new_id = halls[-1]["id"] + 1 if halls else 1
    halls.append({
        "id": new_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    })
    print(f"'{name}' залы кошулду (ID: {new_id}).")

def show_halls(halls):
    if not halls:
        print("Кинозалдар жок.")
        return
    for h in halls:
        total = h["rows"] * h["seats_per_row"]
        print(f"ID: {h['id']} | {h['name']} ({h['rows']} катар x {h['seats_per_row']} орун = {total} орун)")