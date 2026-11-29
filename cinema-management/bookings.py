def add_booking(bookings, sessions, halls):
    if not sessions:
        print("Ката: Азырынча сеанстар жок!")
        return

    print("\n--- Сеанстар ---")
    for s in sessions:
        print(f"ID: {s['id']} | Фильм ID: {s['movie_id']} | Зал ID: {s['hall_id']} | {s['date']} {s['time']}")

    try:
        session_id = int(input("Сеанстын ID номери: "))
    except ValueError:
        print("Ката: ID сан болушу керек!")
        return

    session = next((s for s in sessions if s["id"] == session_id), None)
    if not session:
        print("Ката: Мындай сеанс жок!")
        return

    hall = next((h for h in halls if h["id"] == session["hall_id"]), None)
    if not hall:
        print("Ката: Сеанска тиешелүү зал табылган жок!")
        return

    customer_name = input("Кардардын аты: ").strip()
    if not customer_name:
        print("Ката: Кардардын аты бош болбошу керек!")
        return

    try:
        row = int(input(f"Катар (1-{hall['rows']}): "))
        seat = int(input(f"Орун (1-{hall['seats_per_row']}): "))
    except ValueError:
        print("Ката: Сан жазыңыз!")
        return

    if not (1 <= row <= hall["rows"] and 1 <= seat <= hall["seats_per_row"]):
        print("Ката: Мындай катар же орун бул залда жок!")
        return

    for b in bookings:
        if b["session_id"] == session_id and b["row"] == row and b["seat"] == seat:
            print("Ката: Бул орун мурунтан эле брондолгон!")
            return

    new_id = bookings[-1]["id"] + 1 if bookings else 1
    bookings.append({
        "id": new_id,
        "session_id": session_id,
        "customer_name": customer_name,
        "row": row,
        "seat": seat
    })
    print(f"Орун ийгиликтүү брондолду (Бронь ID: {new_id}).")

def show_bookings(bookings, sessions):
    if not bookings:
        print("Брондор жок.")
        return
    for b in bookings:
        session = next((s for s in sessions if s["id"] == b["session_id"]), None)
        time_info = f"{session['date']} {session['time']}" if session else "Белгисиз сеанс"
        print(f"ID: {b['id']} | Сеанс: {b['session_id']} ({time_info}) | Кардар: {b['customer_name']} | Катар: {b['row']}, Орун: {b['seat']}")

def cancel_booking(bookings):
    if not bookings:
        print("Жокко чыгарууга бронь жок.")
        return
    try:
        b_id = int(input("Жокко чыгаруу үчүн бронь ID номерин жазыңыз: "))
        for b in bookings:
            if b["id"] == b_id:
                bookings.remove(b)
                print("Бронь жокко чыгарылды.")
                return
        print("Ката: Мындай бронь ID табылган жок.")
    except ValueError:
        print("Ката: Сан жазыңыз!")
