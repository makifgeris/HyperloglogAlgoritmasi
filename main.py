from hyperloglog import HyperLogLog


def main():
    hll = HyperLogLog(p=10, hash_bits=64)

    data = [f"user_{i}" for i in range(100000)]
    hll.update(data)

    print("Gerçek kardinalite:", len(set(data)))
    print("HLL tahmini:", round(hll.estimate()))

    # Merge örneği
    h1 = HyperLogLog(p=10, hash_bits=64)
    h2 = HyperLogLog(p=10, hash_bits=64)

    part1 = [f"user_{i}" for i in range(50000)]
    part2 = [f"user_{i}" for i in range(30000, 100000)]

    h1.update(part1)
    h2.update(part2)

    merged = h1.merge(h2)

    exact = len(set(part1).union(set(part2)))

    print("\n--- Merge Testi ---")
    print("Gerçek birleşim kardinalitesi:", exact)
    print("Birleşik HLL tahmini:", round(merged.estimate()))


if __name__ == "__main__":
    main()