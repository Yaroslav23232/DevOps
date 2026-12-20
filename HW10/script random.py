#!/usr/bin/env python3

import random


def usr_number():
    while True:
        user_input = input("Введіть число: ")
        try:
            return int(user_input)
        except ValueError:
            print("Будь ласка, введіть коректне ціле число.")


def get_random_number():
    random_number = random.randint(1, 100)
    return random_number


def porivn_number(user_num, rnd_num):
    if user_num == rnd_num:
        print("Вітаємо! Ви вгадали правильне число.")
        return True
    elif user_num > rnd_num:
        print("Занадто високо")
    else:
        print("Занадто низько")
    return False


def main():
    rnd_number = get_random_number()
    max_attempts = 5

    for _ in range(max_attempts):
        input_number = usr_number()
        if porivn_number(input_number, rnd_number):
            return

    print(f"Вибачте, у вас закінчилися спроби. Правильний номер був {rnd_number}")


if __name__ == "__main__":
    main()