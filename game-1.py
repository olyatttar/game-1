import random

def start_game():
    choices = ["камень", "ножницы", "бумага"]
    print("Добро пожаловать в игру!")

    user_input = input("Введите ваш выбор (камень, ножницы или бумага): ").lower()
    comp_input = random.choice(choices)

    print(f"Компьютер выбрал: {comp_input}")

    if user_input == comp_input:
        print("Ничья!")
    elif (user_input == "камень" and comp_input == "ножницы") or \
         (user_input == "ножницы" and comp_input == "бумага") or \
         (user_input == "бумага" and comp_input == "камень"):
        print("Поздравляю! Вы победили!")
    else:
        print("Увы, компьютер оказался сильнее.")

if __name__ == "__main__":
    start_game()
    input("\nНажмите Enter, чтобы выйти...")

