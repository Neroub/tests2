import requests

def get_cat_fact():
   response = requests.get("https://catfact.ninja/fact")
   if response.status_code == 200:
      data = response.json()
      print(data["fact"])
   else:
      print("Ошибка загрузки факта.")

def get_random_joke():
   response = requests.get("https://official-joke-api.appspot.com/random_joke")
   if response.status_code == 200:
      data = response.json()
      print(data["setup"], data["punchline"])
   else:
      print("Ошибка загрузки шутки.")

def get_random_user():
   response = requests.get("https://randomuser.me/api")
   if response.status_code == 200:
      user = response.json()["results"][0]
      name = f"{user['gender'].capitalize()}, {user['name']['title']} {user['name']['first']} {user['name']['last']}"
      email = user["email"]
      location = f"{user['location']['city']}, {user['location']['country']}"
      print("🧍 Случайный пользователь:")
      print(f"Имя: {name}")
      print(f"E-mail: {email}")
      print(f"Местоположение: {location}")
   else:
      print("Ошибка загрузки пользователя.")

def get_dog_image():
   response = requests.get("https://dog.ceo/api/breeds/image/random")
   if response.status_code == 200:
      data = response.json()
      print(data["message"])
   else:
      print("Ошибка загрузки собаки")

main = True
while main:
   print("\n=== Мир случайностей ===")
   print("1 — Факт о котике")
   print("2 — Случайная шутка")
   print("3 — Информация о случайном пользователе")
   print("4 — Случайное фото собаки")
   print("5 — Выход")

   choice = input("Выберите действие (1–5): ")

   if choice == "1":
      get_cat_fact()
   elif choice == "2":
      get_random_joke()
   elif choice == "3":
      get_random_user()
   elif choice == "4":
      get_dog_image()
   elif choice == "5":
      print("До встречи!")
      main = False
   else:
      print("Неверный выбор. Попробуйте снова.")