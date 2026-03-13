import math
import hashlib
from typing import Iterable



class HyperLogLog:
    def __init__(self, p: int = 10, hash_bits: int = 64):
        """
        p: bucket index için kullanılan bit sayısı
        m = 2^p register vardır.
        hash_bits: 32 veya 64 seçilebilir.
        """
        if not (4 <= p <= 16):
            raise ValueError("p değeri 4 ile 16 arasında olmalıdır.")
        if hash_bits not in (32, 64):
            raise ValueError("hash_bits yalnızca 32 veya 64 olabilir.")

        self.p = p
        self.m = 1 << p
        self.hash_bits = hash_bits
        self.registers = [0] * self.m

    def _alpha_m(self) -> float:
        if self.m == 16:
            return 0.673
        elif self.m == 32:
            return 0.697
        elif self.m == 64:
            return 0.709
        else:
            return 0.7213 / (1 + 1.079 / self.m)

    def _hash(self, value) -> int:
        """
        Yüksek kaliteli hash için BLAKE2b kullanıyoruz.
        64-bit veya 32-bit çıktı üretiyoruz.
        """
        value_bytes = str(value).encode("utf-8")

        if self.hash_bits == 64:
            digest = hashlib.blake2b(value_bytes, digest_size=8).digest()
        else:
            digest = hashlib.blake2b(value_bytes, digest_size=4).digest()

        return int.from_bytes(digest, byteorder="big", signed=False)

    def _leading_zeros(self, x: int, width: int) -> int:
        """
        width bitlik gösterimde baştaki sıfır sayısını döndürür.
        """
        if x == 0:
            return width
        return width - x.bit_length()

    def add(self, value) -> None:
        x = self._hash(value)

        # İlk p bit bucket index
        bucket = x >> (self.hash_bits - self.p)

        # Kalan bitler
        remaining_bits = self.hash_bits - self.p
        w = x & ((1 << remaining_bits) - 1)

        # rho(w) = leading zeros + 1
        rank = self._leading_zeros(w, remaining_bits) + 1

        self.registers[bucket] = max(self.registers[bucket], rank)

    def update(self, values: Iterable) -> None:
        for v in values:
            self.add(v)

    def estimate_raw(self) -> float:
        z = sum(2.0 ** (-r) for r in self.registers)
        return self._alpha_m() * (self.m ** 2) / z

    def estimate(self) -> float:
        """
        Bias correction + small range + large range correction
        """
        e = self.estimate_raw()

        # Small range correction
        v = self.registers.count(0)
        if e <= (5.0 / 2.0) * self.m and v > 0:
            return self.m * math.log(self.m / v)

        # Large range correction (özellikle 32-bit için anlamlı)
        if self.hash_bits == 32:
            two_pow = 2 ** 32
            if e > (1.0 / 30.0) * two_pow:
                return -two_pow * math.log(1.0 - (e / two_pow))

        return e

    def merge(self, other: "HyperLogLog") -> "HyperLogLog":
        """
        İki HLL yapısını veri kaybı olmadan birleştirir.
        Register bazında max alınır.
        """
        if self.p != other.p or self.hash_bits != other.hash_bits:
            raise ValueError("Merge için iki HLL aynı p ve hash_bits değerine sahip olmalıdır.")

        merged = HyperLogLog(p=self.p, hash_bits=self.hash_bits)
        merged.registers = [
            max(a, b) for a, b in zip(self.registers, other.registers)
        ]
        return merged

    def __len__(self):
        return int(self.estimate())

    def __repr__(self):
        return f"HyperLogLog(p={self.p}, m={self.m}, estimate={self.estimate():.2f})"