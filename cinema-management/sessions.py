def add_session(sessions, movies, halls):
    if not movies or not halls:
        print("Ката: Сеанс түзүү үчүн кеминде 1 фильм жана 1 зал болушу керек!")
        return

    print("\n--- Фильмдер ---")
    for m in movies:
        print(f"ID: {m['id']} - {m['title']}")
    print("\n--- Залдар ---")
    for h in halls:
        print(f"ID: {h['id']} - {h['name']}")

    try:
        movie_id = int(input("Фильмдин ID номери: "))
        hall_id = int(input("Залдын ID номери: "))
    except ValueError:
        print("Ката: ID сан болушу керек!")
        return

    if not any(m["id"] == movie_id for m in movies):
        print("Ката: Мындай фильм табылган жок!")
        return
    if not any(h["id"] == hall_id for h in halls):
        print("Ката: Мындай зал табылган жок!")
        return

    date = input("Дата (ГГГГ-ММ-ДД): ").strip()
    time = input("Убакыт (ЧЧ:ММ): ").strip()
    if not date or not time:
        print("Ката: Дата жана убакыт бош болбошу керек!")
        return

    new_id = sessions[-1]["id"] + 1 if sessions else 1
    sessions.append({
        "id": new_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time
    })
    print(f"Сеанс түзүлдү (ID: {new_id}).")

def show_sessions(sessions, movies, halls):
    if not sessions:
        print("Сеанстар жок.")
        return
    for s in sessions:
        movie_title = next((m["title"] for m in movies if m["id"] == s["movie_id"]), "Белгисиз")
        hall_name = next((h["name"] for h in halls if h["id"] == s["hall_id"]), "Белгисиз")
        print(f"ID: {s['id']} | {movie_title} | {hall_name} | {s['date']} {s['time']}")
