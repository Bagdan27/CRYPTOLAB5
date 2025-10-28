import numpy as np
import galois
import sys


try:
    GF = galois.GF(2 ** 5, irreducible_poly=37)
    print(f"Завдання 1: Створено поле {GF.name} з p=32 ({GF.irreducible_poly}).\n")
except Exception as e:
    print(f"Помилка при створенні поля Галуа: {e}")
    print("Будь ласка, переконайтеся, що бібліотека 'galois' встановлена: pip install galois")
    sys.exit()

# алфавіт
ALPHABET = 'АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
char_to_int = {char: i for i, char in enumerate(ALPHABET)}
int_to_char = {i: char for i, char in enumerate(ALPHABET)}


M = 2

def text_to_vectors(text: str, m: int, pad_char: str = 'Ъ') -> list[galois.FieldArray]:
    if len(text) % m != 0:
        text += pad_char * (m - len(text) % m)

    vectors = []
    for i in range(0, len(text), m):
        block = text[i:i + m]
        num_vector = [char_to_int[char] for char in block]
        vectors.append(GF(num_vector))
    return vectors


def vectors_to_text(vectors: list[galois.FieldArray]) -> str:
    text = ""
    for v in vectors:
        for num in v:
            text += int_to_char[int(num)]
    return text

def matrix_to_text(matrix: galois.FieldArray) -> str:
    text = ""
    for row in matrix:
        for num in row:
            text += int_to_char[int(num)]
    return text




print("Завдання 2: Шифрування ")
MY_SURNAME = "АНИСТРАТЕНКО"
MY_NAME = "БОГДАН"



key_text = (MY_SURNAME + 'Ъ' * (M * M))[:M * M]
key_nums = [char_to_int[c] for c in key_text]
K = GF(np.array(key_nums).reshape(M, M))

print(f"Ключова матриця K (з '{key_text}'):\n{K}\n")
print(f"Відкритий текст (P): '{MY_NAME}'")
p_vectors = text_to_vectors(MY_NAME, M)
print(f"Вектори P (з доповненням): {[list(v) for v in p_vectors]}")

#Шифрування
c_vectors = [p @ K for p in p_vectors]
c_text = vectors_to_text(c_vectors)

print(f"\nШифрування (C = P @ K)...")
print(f"Вектори C: {[list(v) for v in c_vectors]}")
print(f"Шифротекст (C): '{c_text}'")





print("\nЗавдання 3: Розшифрування")

try:
# обернена матриця
    K_inv = np.linalg.inv(K)
    print(f"Обернена матриця K^-1:\n{K_inv}\n")

# Розшифрування
    p_dec_vectors = [c @ K_inv for c in c_vectors]
    p_dec_text = vectors_to_text(p_dec_vectors)

    print(f"Розшифрування (P = C @ K^-1)...")
    print(f"Вектори P (розшифровані): {[list(v) for v in p_dec_vectors]}")
    print(f"Розшифрований текст: '{p_dec_text}'")

#Перевіяжмо
    original_padded_text = vectors_to_text(p_vectors)
    if p_dec_text == original_padded_text:
        print("\nРозшифрований текст збігається з оригіналом.")
    else:
        print(f"\nТексти не збігаються. ({p_dec_text} != {original_padded_text})")

except np.linalg.LinAlgError:
    print(f"\nКлючова матриця K є сингулярною (визначник = 0) і не має оберненої.")




print("\nЗавдання 4: Злам ключа")

P_KNOWN_TEXT = "ЭСКАЛАТОР"
C_KNOWN_TEXT = "ЦЮЖЧПТПСК"
print(f"Відомий відкритий текст P: '{P_KNOWN_TEXT}'")
print(f"Відомий шифротекст C:     '{C_KNOWN_TEXT}'\n")


if len(P_KNOWN_TEXT) < M * M or len(C_KNOWN_TEXT) < M * M:
    print(f"Помилка: Для зламу ключа {M}x{M} потрібно щонайменше {M * M} символів P та C.")
else:
    p_crack_nums = [char_to_int[c] for c in P_KNOWN_TEXT[:M * M]]
    c_crack_nums = [char_to_int[c] for c in C_KNOWN_TEXT[:M * M]]
    P_matrix = GF(np.array(p_crack_nums).reshape(M, M))
    C_matrix = GF(np.array(c_crack_nums).reshape(M, M))

    print(f"Матриця P (з 'ЭСКА'):\n{P_matrix}\n")
    print(f"Матриця C (з 'ЦЮЖЧ'):\n{C_matrix}\n")

    try:
        P_inv = np.linalg.inv(P_matrix)
        print(f"Матриця P^-1:\n{P_inv}\n")
        K_found = P_inv @ C_matrix
        print(f"Знайдена матриця ключа (K = P⁻¹ @ C):\n{K_found}\n")

#матрицю K назад у слово
        key_word = matrix_to_text(K_found)
        print(f"Знайдене ключове слово: '{key_word}'")

    except np.linalg.LinAlgError:
        print("Матриця P, складена з відкритого тексту, є сингулярною.")
        print(" Неможливо знайти P^-1. Спробуйте інший блок тексту (якщо є).")
