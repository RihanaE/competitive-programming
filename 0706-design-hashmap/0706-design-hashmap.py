class MyHashMap:

    def __init__(self):
        self.size = 1009
        self.buckets = [[] for _ in range(self.size)]

    def put(self, key: int, value: int) -> None:
        bucket = self.buckets[key % self.size]

        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return

        bucket.append([key, value])

    def get(self, key: int) -> int:
        bucket = self.buckets[key % self.size]

        for stored_key, value in bucket:
            if stored_key == key:
                return value

        return -1

    def remove(self, key: int) -> None:
        bucket = self.buckets[key % self.size]

        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(i)
                return