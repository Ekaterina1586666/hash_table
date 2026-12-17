# 01 и 02. Класс HashTable с методом цепочек (для разрешения коллизий) и методом resize
class HashTable:
    def __init__(self, size: int = 5):
        self.size = size
        self.count = 0
        self.table = [[] for _ in range(self.size)]

    def _hash(self, key) -> int:
        """Вычисляет индекс корзины для ключа."""
        return hash(key) % self.size

    def insert(self, key, value) -> None:
        """01. Вставка или обновление пары ключ-значение."""
        # Автоматически расширяем таблицу при коэффициенте заполнения > 0.7
        if (self.count + 1) / self.size > 0.7:
            self.resize()

        index = self._hash(key)
        bucket = self.table[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.count += 1

    def search(self, key):
        """01. Поиск значения по ключу. Возвращает значение или None, если ключ не найден."""
        index = self._hash(key)
        bucket = self.table[index]

        for k, v in bucket:
            if k == key:
                return v
        return None

    def delete(self, key) -> bool:
        """01. Удаление элемента по ключу. Возвращает True при успехе, иначе False."""
        index = self._hash(key)
        bucket = self.table[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.count -= 1
                return True
        return False

    def resize(self) -> None:
        """02. Увеличивает размер хеш-таблицы вдвое и перераспределяет все элементы."""
        old_table = self.table
        self.size *= 2
        self.table = [[] for _ in range(self.size)]
        self.count = 0

        for bucket in old_table:
            for key, value in bucket:
                index = self._hash(key)
                self.table[index].append((key, value))
                self.count += 1


# 03. Простая хеш-функция: сумма ASCII-кодов всех символов строки
def ascii_hash(text: str) -> int:
    return sum(ord(char) for char in text)


# 04. Словарь на основе написанной хеш-функции (ключ — строка, значение — её хеш)
def add_to_hash_dict(hash_dict: dict, key: str) -> None:
    """Добавляет строку и её ASCII-хеш в словарь."""
    hash_dict[key] = ascii_hash(key)


def get_from_hash_dict(hash_dict: dict, key: str):
    """Ищет хеш-значение по ключу в словаре."""
    return hash_dict.get(key, None)


if __name__ == "__main__":
    print("=== 01 и 02. Тестирование HashTable и метода resize ===")
    ht = HashTable(size=5)
    print(f"Начальный размер таблицы: {ht.size}")

    # Добавляем 10 элементов (таблица автоматически расширится с 5 -> 10 -> 20)
    for i in range(1, 11):
        ht.insert(f"key_{i}", i * 100)
        print(f"Добавлен key_{i} -> текущий размер таблицы: {ht.size}, элементов: {ht.count}")

    print("\nПроверка поиска и удаления:")
    print("Поиск 'key_4':", ht.search("key_4"))
    print("Поиск 'key_99':", ht.search("key_99"))
    print("Удаление 'key_4':", ht.delete("key_4"))
    print("Поиск 'key_4' после удаления:", ht.search("key_4"))

    print("\n=== 03. Тестирование ASCII хеш-функции ===")
    sample_str = "Python"
    print(f"Хеш строки '{sample_str}': {ascii_hash(sample_str)}")

    print("\n=== 04. Словарь строк и их хеш-значений ===")
    strings_hash_dict = {}
    for word in ["apple", "banana", "cherry", "data"]:
        add_to_hash_dict(strings_hash_dict, word)

    print("Содержимое словаря:", strings_hash_dict)
    print("Поиск значения по ключу 'cherry':", get_from_hash_dict(strings_hash_dict, "cherry"))
    print("Поиск несуществующего ключа 'orange':", get_from_hash_dict(strings_hash_dict, "orange"))
