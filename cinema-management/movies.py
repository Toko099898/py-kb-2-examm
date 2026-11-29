def add_movie(movies):
    title = input("Фильмдин аты: ").strip()
    if not title:
        print("Ката: Фильмдин аты бош болбошу керек!")
        return
    genre = input("Жанры: ").strip()
    try:
        duration = int(input("Узактыгы (мүнөт): "))
        if duration <= 0:
            print("Ката: Узактыгы 0дөн чоң болушу керек!")
            return
    except ValueError:
        print("Ката: Сан жазыңыз!")
        return

    new_id = movies[-1]["id"] + 1 if movies else 1
    movies.append({"id": new_id, "title": title, "genre": genre, "duration": duration})
    print(f"Фильм '{title}' кошулду (ID: {new_id}).")

def show_movies(movies):
    if not movies:
        print("Фильмдер жок.")
        return
    for m in movies:
        print(f"ID: {m['id']} | {m['title']} ({m['genre']}) - {m['duration']} мин.")

def delete_movie(movies):
    show_movies(movies)
    if not movies:
        return
    try:
        m_id = int(input("Өчүрүү үчүн фильмдин ID номерин жазыңыз: "))
        for m in movies:
            if m["id"] == m_id:
                movies.remove(m)
                print("Фильм өчүрүлдү.")
                return
        print("Ката: Мындай ID табылган жок.")
    except ValueError:
        print("Ката: Туура ID жазыңыз!")
