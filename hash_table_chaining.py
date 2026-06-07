class HashTableChaining:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(self.size)]
        self.count = 0

    def _hash(self, key):
        return hash(key) % self.size

    def _load_factor(self):
        return self.count / self.size

    def _resize(self):
        old_table = self.table
        self.size = self.size * 2
        self.table = [[] for _ in range(self.size)]
        self.count = 0

        for chain in old_table:
            for key, value in chain:
                self.insert(key, value)

    def insert(self, key, value):
        if self._load_factor() > 0.75:
            self._resize()

        index = self._hash(key)

        for i, pair in enumerate(self.table[index]):
            if pair[0] == key:
                self.table[index][i] = (key, value)
                return

        self.table[index].append((key, value))
        self.count += 1

    def search(self, key):
        index = self._hash(key)

        for stored_key, value in self.table[index]:
            if stored_key == key:
                return value

        return None

    def delete(self, key):
        index = self._hash(key)

        for i, pair in enumerate(self.table[index]):
            if pair[0] == key:
                del self.table[index][i]
                self.count -= 1
                return True

        return False

    def display(self):
        for i, chain in enumerate(self.table):
            print(i, chain)


if __name__ == "__main__":
    ht = HashTableChaining()

    ht.insert("name", "Teja")
    ht.insert("major", "Computer Science")
    ht.insert("course", "Algorithms and Data Structures")

    print("Search name:", ht.search("name"))
    print("Search major:", ht.search("major"))

    ht.delete("course")

    print("After deleting course:")
    ht.display()