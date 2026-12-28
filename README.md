# Dijital Kültür Hafızası

Bilmediğini uydurmayan, sahibine soran kültürel miras kütüphanesi (demo).

## Bilgisayarda çalıştırma
```
pip install -r requirements.txt
streamlit run app.py
```

## Dosyalar
| Dosya | Görevi |
|---|---|
| `app.py` | Ekran ve sohbet akışı |
| `beyin.py` | Ön işleme, MobileNetV3, kosinüs benzerliği, karar |
| `kilim.py` | Eserin sayılarından motif dokur |
| `model/` | MobileNetV3-Small (ONNX) ve ortalama vektör |
| `ornekler/` | Örnek çizimler |

## Eşikler nereden geliyor?
1000 ImageNet örnek fotoğrafı kullanıldı. Her fotoğrafın döndürülmüş, kırpılmış ve ışığı
değiştirilmiş bir kopyası üretildi, 10 başka fotoğraf arasında tanınıp tanınmadığına bakıldı.

| Eşik | Aynı fotoğrafı tanıma | Yabancı fotoğrafa "tanıdım" deme |
|---|---|---|
| 0,45 | %100 | %0,8 |
| 0,60 | %99,1 | %0,1 |
| 0,65 | %98,1 | %0,1 |

Bu, bilgisayarda benzetilmiş çekimlerin sonucudur; gerçek eserlerle ölçülmüş başarı değildir.

## Sınırlar
- Uzman onayı ve dil modeli yok. Araştırma adımı yalnızca Türkçe Vikipedi'ye bakar.
- Eklenenler sunucunun belleğinde durur, uygulama yeniden başlayınca silinir.

Model ağırlıkları: github.com/d-li14/mobilenetv3.pytorch (MIT, Duo LI).
