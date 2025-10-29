class HashTable:
    def __init__(self, capacity=8, load_factor_threshold=0.75):
        self.capacity = capacity
        self.load_factor_threshold = load_factor_threshold
        self.table = [[] for _ in range(capacity)]
        self.size = 0
        self.collisions = 0

    def _encode_name(self, name):
        name = name.lower()
        code = [ord(ch) - 96 for ch in name if ch.isalpha()]
        return sum(code)

    def _hash(self, name):
        encoded = self._encode_name(name)
        h = (encoded * 31) % self.capacity
        return h

    def insert(self, name, phone):
        index = self._hash(name)
        bucket = self.table[index]
        for i, (k, v) in enumerate(bucket):
            if k == name:
                bucket[i] = (name, phone)
                return
        if len(bucket) > 0:
            self.collisions += 1

        bucket.append((name, phone))
        self.size += 1
        if self.size / self.capacity > self.load_factor_threshold:
            self._rehash()

    def find(self, name):
        index = self._hash(name)
        bucket = self.table[index]
        for k, v in bucket:
            if k == name:
                return v
        return None

    def delete(self, name):
        index = self._hash(name)
        bucket = self.table[index]
        for i, (k, v) in enumerate(bucket):
            if k == name:
                del bucket[i]
                self.size -= 1
                return True
        return False

    def _rehash(self):
        old_table = self.table
        self.capacity *= 2
        self.table = [[] for _ in range(self.capacity)]
        self.size = 0
        self.collisions = 0

        for bucket in old_table:
            for name, phone in bucket:
                self.insert(name, phone)

    def stats(self):
        non_empty_buckets = [b for b in self.table if len(b) > 0]
        avg_length = sum(len(b) for b in non_empty_buckets) / len(non_empty_buckets) if non_empty_buckets else 0

        return {
            "Кількість відер": self.capacity,
            "Кількість записів": self.size,
            "Кількість колізій": self.collisions,
            "Середня довжина списків": round(avg_length, 2)
        }

if __name__ == "__main__":
    phonebook = HashTable()

    phonebook.insert("Oleg", "0501234567")
    phonebook.insert("Maria", "0671112233")
    phonebook.insert("Andriy", "0639876543")
    phonebook.insert("Olena", "0507654321")
    phonebook.insert("Oleh", "0501239999")

    print("Телефонна книга:")
    for name in ["Oleg", "Maria", "Olena", "Taras"]:
        print(f"{name} - {phonebook.find(name)}")

    print("\nВидалення Maria:", phonebook.delete("Maria"))
    print("Maria -", phonebook.find("Maria"))

    print("\nСтатистика:", phonebook.stats())
