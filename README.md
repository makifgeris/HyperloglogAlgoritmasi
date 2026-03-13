# HyperLogLog Implementation – Cardinality Estimation

Bu proje, Büyük Veri Analitiği dersi kapsamında **HyperLogLog (HLL)** algoritmasının sıfırdan implementasyonunu ve analizini içermektedir.

HyperLogLog, büyük veri kümelerinde **benzersiz eleman sayısını (cardinality)** yaklaşık olarak tahmin etmek için kullanılan **olasılıksal bir veri yapısıdır**.

---

# Projenin Amacı

Bu çalışmanın amacı:

- Cardinality estimation problemini incelemek
- HyperLogLog algoritmasını sıfırdan implement etmek
- Hash tabanlı bucketing mekanizmasını tasarlamak
- Register veri yapısını oluşturmak
- Harmonik ortalama ile tahmin hesaplamak
- Küçük ve büyük veri düzeltmelerini uygulamak
- HLL veri yapılarının merge edilmesini göstermek
- Algoritmanın teorik ve deneysel hata analizini yapmak

---

# Cardinality Estimation Problemi

Büyük veri sistemlerinde sık karşılaşılan problemlerden biri **benzersiz eleman sayısını hesaplamaktır**.

Örneğin:

- Web sitelerinde benzersiz kullanıcı sayısı
- Ağ trafiğinde farklı IP adresleri
- Log sistemlerinde farklı olay türleri

Geleneksel yöntemlerde tüm verilerin saklanması gerekir ve bu da yüksek bellek maliyetine yol açar.

HyperLogLog algoritması ise bu problemi **çok düşük bellek kullanarak yaklaşık olarak çözer.**

---

# HyperLogLog Algoritması

HyperLogLog algoritması şu adımlarla çalışır:

1. Her veri elemanı bir **hash fonksiyonundan geçirilir**
2. Hash değerinin ilk **p biti bucket seçimi için kullanılır**
3. Kalan bitlerde **leading zero sayısı hesaplanır**
4. Her bucket için maksimum sıfır uzunluğu register içinde tutulur
5. Son aşamada tüm register değerleri kullanılarak cardinality tahmini yapılır

---

# Kullanılan Bileşenler

Bu projede aşağıdaki bileşenler implement edilmiştir:

- Hash fonksiyonu (BLAKE2b)
- Bucketing mekanizması
- Register veri yapısı
- Leading zero hesaplama
- Harmonik ortalama ile cardinality estimation
- Small range correction
- Large range correction
- Merge işlemi

---

# Cardinality Tahmin Formülü

HyperLogLog tahmin formülü:

E = αm × m² × ( ∑ 2^(-Mj) )^-1

Burada:

- **m** = register sayısı
- **Mj** = register değerleri
- **αm** = bias correction sabiti

---

# Teorik Hata Analizi

HyperLogLog algoritmasının bağıl standart hatası yaklaşık olarak:

RSE ≈ 1.04 / √m

Burada:

- **m = 2^p** register sayısını temsil eder.

Register sayısı arttıkça tahmin hatası azalır ancak bellek kullanımı artar.

---

# Merge Özelliği

HyperLogLog veri yapılarının önemli özelliklerinden biri **birleştirilebilir olmalarıdır.**

İki farklı HLL veri yapısı şu şekilde birleştirilir:

M_merge[j] = max(M1[j], M2[j])

Bu özellik sayesinde dağıtık sistemlerde farklı makinelerde hesaplanan HLL yapıları kolayca birleştirilebilir.

---

# Proje Dosya Yapısı


hyperloglog-project

── hyperloglog.py



── main.py




── experiments.py


Dosyaların görevleri:

**hyperloglog.py**

HyperLogLog algoritmasının implementasyonu.

İçerir:

- hash fonksiyonu
- bucket seçimi
- register güncelleme
- cardinality tahmini
- merge işlemi

---

**main.py**

Algoritmanın örnek kullanımını gösterir.

- veri üretir
- cardinality tahmini yapar
- merge işlemini test eder

---

**experiments.py**

Algoritmanın deneysel hata analizini yapar.

Farklı bucket sayıları için:

- gerçek cardinality
- HLL tahmini
- ortalama göreli hata

hesaplanır.

---

# Programın Çalıştırılması

Python kurulu olduktan sonra proje klasöründe terminal açılır.

Algoritmayı çalıştırmak için:


python main.py


Örnek çıktı:


Gerçek kardinalite: 100000
HLL tahmini: 97325


---

# Deneysel Analiz

Hata analizini çalıştırmak için:


python experiments.py


Örnek çıktı:


p m ortalama_goreli_hata
4 16 0.159
6 64 0.104
8 256 0.046
10 1024 0.026
12 4096 0.014
14 16384 0.006


Sonuçlar register sayısı arttıkça tahmin hatasının azaldığını göstermektedir.

---

# Sonuç

Bu projede HyperLogLog algoritması sıfırdan implement edilmiş ve performansı analiz edilmiştir.

Sonuçlar göstermektedir ki HyperLogLog algoritması:

- düşük bellek kullanımı sağlar
- büyük veri sistemleri için uygundur
- cardinality estimation problemini verimli şekilde çözer

---

# Kullanılan Teknolojiler

- Python
- Visual Studio Code
- HyperLogLog algoritması
