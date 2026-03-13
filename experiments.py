import random
from hyperloglog import HyperLogLog


def run_experiment(cardinality=100000, trials=20, p_values=(4, 6, 8, 10, 12, 14)):
    results = []

    for p in p_values:
        errors = []
        for _ in range(trials):
            data = [random.randint(0, 10**9) for _ in range(cardinality)]
            exact = len(set(data))

            hll = HyperLogLog(p=p, hash_bits=64)
            hll.update(data)
            est = hll.estimate()

            relative_error = abs(est - exact) / exact
            errors.append(relative_error)

        avg_error = sum(errors) / len(errors)
        results.append((p, 2**p, avg_error))

    return results


if __name__ == "__main__":
    out = run_experiment()
    print("p\tm\tortalama_goreli_hata")
    for p, m, err in out:
        print(f"{p}\t{m}\t{err:.6f}")