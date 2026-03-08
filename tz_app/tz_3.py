"""
Есть простой словарь. Реализовать функцию, которая поменяет местами ключ и значение исходного словаря.
"""


def swith_k_v(random_dict):
    result_swith = {}
    for key, value in random_dict:
        try:
            hash(value)
            result_swith[value] = key
        except Exception:
            raise ValueError("Value not hashed")
