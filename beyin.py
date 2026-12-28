"""Uygulamanın beyni: fotoğrafı sayılara çevirir ve kayıtlarla karşılaştırır."""
from pathlib import Path

import numpy as np
import onnxruntime as ort
from PIL import Image, ImageOps

# Eşikler 1000 fotoğrafla ölçülerek seçildi (README'de anlatılıyor).
TANIDIM = 0.62
EMIN_DEGILIM = 0.45

ORT = np.array([0.485, 0.456, 0.406], dtype=np.float32)
SAPMA = np.array([0.229, 0.224, 0.225], dtype=np.float32)


def yol(klasor, dosya):
    """Dosyayı kendi klasöründe, orada yoksa app.py'nin yanında arar."""
    ana = Path(__file__).parent
    return str(ana / klasor / dosya if (ana / klasor / dosya).exists() else ana / dosya)


class Beyin:
    def __init__(self):
        self.model = ort.InferenceSession(
            yol("model", "mobilenetv3_small.onnx"), providers=["CPUExecutionProvider"]
        )
        self.ortalama = np.load(yol("model", "ortalama.npy"))

    def on_isleme(self, foto: Image.Image) -> np.ndarray:
        """1. Ön işleme: fotoğrafı düzelt, ortadan kare kes, 224x224 yap."""
        foto = ImageOps.exif_transpose(foto).convert("RGB")
        foto = ImageOps.fit(foto, (224, 224), Image.BILINEAR)
        x = (np.asarray(foto, dtype=np.float32) / 255 - ORT) / SAPMA
        return x.transpose(2, 0, 1)[None]

    def ozellik(self, foto: Image.Image) -> np.ndarray:
        """2. Özellik çıkarma: MobileNetV3 fotoğrafı 576 sayıya çevirir."""
        v = self.model.run(None, {"foto": self.on_isleme(foto)})[0][0]
        v = v - self.ortalama
        return v / np.linalg.norm(v)


def karsilastir(vektor, kayitlar):
    """3. Kosinüs benzerliği: her kaydın en benzer fotoğrafının puanı, büyükten küçüğe."""
    puanlar = [(max(float(vektor @ v) for v in k["vektorler"]), k) for k in kayitlar]
    return sorted(puanlar, key=lambda p: p[0], reverse=True)


def karar(puan):
    """4. Karar: benzerlik eşiğin altındaysa uydurmak yerine 'bilmiyorum' de."""
    if puan >= TANIDIM:
        return "tanidim"
    if puan >= EMIN_DEGILIM:
        return "emin_degilim"
    return "bilmiyorum"
