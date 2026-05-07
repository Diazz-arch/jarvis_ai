from chatbot import get_response, set_user_name

print("=== Jarvis AI (Gemini) ===")

name = input("Masukkan nama kamu: ")
set_user_name(name)

print(f"Jarvis: Halo {name}, gue Jarvis. Ada yang bisa gue bantu?")

while True:
    user_input = input("Kamu: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Jarvis: Sampai ketemu lagi!")
        break

    response = get_response(user_input)
    print("Jarvis:", response)