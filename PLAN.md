# Project 2 Planı: El yazısı harf üreten GAN

Biten işi `[x]` ile işaretleyelim.

## Hoca ne istiyor?

EMNIST Letters veri seti ile el yazısı harf resmi üreten bir **GAN** yapacağız.

| En yüksek not | Ne yapmalıyız |
|---|---|
| 3.0 | **Basic GAN**: rastgele harf üretir |
| 4.0 | **Conditional GAN**: kullanıcı harfi seçer, model o harfi üretir |
| 5.0 | **One-shot generation**: model, eğitimde **olmayan** bir harfi **tek bir örnekten** üretir |

Hedefimiz: **5.0**

## Önemli tarihler

| Tarih | Ne var |
|---|---|
| 2 Aralık 2026 | Hoca ile ön görüşme |
| 15 Aralık 2026 | 5.0 için zorunlu görüşmenin son günü |
| 31 Aralık 2026 | Gece yarısından önce teslim (deadline: 1 Ocak, 00:01) |

## Teslim kuralları

- Teslimi **tek kişi** yapar ve **iki öğrenci numarasını** yazar.
- Notebook içinde fikrimizi ve geliştirme sürecini anlatan yazılar olmalı.
- **Trial and error** göstermeliyiz. Kötü sonuçları silmeyelim.

## 4 bölüm

| Bölüm | İş | Kim | Dosya | Ne zaman |
|---|---|---|---|---|
| 1 | Basic GAN (3.0) | Ceyda | `part1_basic_gan.ipynb` | **Görüşmeden önce** |
| 2 | Conditional GAN (4.0) | Sema | `part2_conditional_gan.ipynb` | **Görüşmeden önce** |
| 3 | One-shot GAN (5.0) | Sonra karar verilecek | `part3_oneshot_gan.ipynb` | 3-15 Aralık |
| 4 | Değerlendirme, rapor, teslim | İkimiz | `gan.ipynb` | 16-29 Aralık |

Bölüm 1 ve 2 **birbirini beklemez**. İkisi de sadece ortak `common.py` dosyasını kullanır.

- Birbirimizden model, kod veya çıktı almamız **gerekmiyor**.
- **Label**'lar veri setinden gelir. Basic GAN sadece `images` kullanır, conditional GAN `images` ve `labels` kullanır.
- İsteğe bağlı: iyi sonuç veren katmanları ve ayarları (**learning rate**, **epoch**) birbirimize söyleyebiliriz.

## `gan.ipynb` ne olacak?

**Silmiyoruz.** Bu bizim **final** dosyamız. İçinde veri kısmı ve yan/aynalı resim sorunu var (hocanın istediği **trial and error**). Şimdilik ikimiz de ona dokunmuyoruz. En sonda her bölümü sırayla buraya kopyalayacağız.

## Ceyda nasıl başlayacak?

1. Repoyu al: `git clone https://github.com/semasertt/emnist-letters-gan.git` (daha önce aldıysan `git pull`)
2. Aşağıdaki **Kurulum** adımlarını yap.
3. `part1_basic_gan.ipynb` dosyasını aç, **Run All** de. Harf resimleri görünmeli.
4. "Bölüm 1" listesindeki işleri sırayla yap.

## Ortak dosya: `common.py`

İki notebook da bunu kullanır. Hazır olanlar:

| İsim | Ne işe yarar |
|---|---|
| `load_data()` | resimleri ve label'ları verir (düzeltilmiş, -1 ile 1 arası) |
| `show_images(images, title)` | en fazla 26 resim gösterir |
| `letters` | `"ABC...Z"` |
| `z_size`, `batch_size` | 100 ve 128 |

Notebook'ların ilk hücreleri (kurulum ve veri) hazır, model kısımları boş.

- [x] `common.py` ve iki notebook iskeleti oluşturuldu
- [ ] Push edildi
- [ ] Ceyda repoyu aldı

## Ortak kurallar

| Konu | Kural |
|---|---|
| Resim şekli | `(N, 1, 28, 28)`, değerler -1 ile 1 arası |
| Generator çıkışı | `(N, 1, 28, 28)`, son katman `Tanh` |
| Noise boyutu | `z_size = 100` |
| Batch | `batch_size = 128` |
| İsimler (bölüm 1) | `basic_G`, `basic_D`, `train_basic` |
| İsimler (bölüm 2) | `cond_G`, `cond_D`, `train_cond` |
| Kayıtlı modeller | `checkpoints/basic_G.pt`, `checkpoints/cond_G.pt` |
| Notebook dili | Basit İngilizce, basit kod |

`common.py` değişecekse önce birbirimize haber verelim.

## Bölüm 1: Basic GAN (Ceyda)

Amaç: harfe benzeyen resimler üretmek. Hangi harfin çıkacağı seçilemez.
**Generator** sadece noise alır, **discriminator** sadece resme bakıp real mi fake mi der.
Dosya: `part1_basic_gan.ipynb`

- [ ] Markdown: generator ve discriminator ne yapar
- [ ] Trial 1: **linear layer**'lı `basic_G` ve `basic_D`
- [ ] **Training loop** (`train_basic`)
- [ ] Training sırasında örnek resimleri göster
- [ ] **Loss** grafiği çiz
- [ ] Trial 2: **convolution layer**'lı GAN (**DCGAN**)
- [ ] İki denemeyi karşılaştır ve gördüklerini yaz
- [ ] Modeli kaydet

## Bölüm 2: Conditional GAN (Sema)

Amaç: istenen harfi üretmek ("B" deyince B).
**Generator** noise ve label alır, **discriminator** resme ve label'a bakıp "bu gerçek bir B mi?" der.
Dosya: `part2_conditional_gan.ipynb`

- [ ] Markdown: **label** neden gerekli
- [ ] `cond_G`: noise ve harf label'ı alır
- [ ] `cond_D`: resim ve harf label'ı alır
- [ ] **Training loop** (`train_cond`)
- [ ] Fonksiyon: girdi bir harf, çıktı o harfin resimleri
- [ ] A-Z için örnek göster: harfler doğru mu?
- [ ] **Loss** grafiği çiz ve gördüklerini yaz
- [ ] Modeli kaydet

## Görüşme: 2 Aralık

- [ ] Bölüm 1 ve 2 sonuçlarını göster (bitmediyse eldeki hali)
- [ ] Bölüm 3 fikrini anlat: generator, label yerine **tek bir örnek resim** ve noise alır; bazı harfler (öneri: X, Y, Z) training'den çıkarılır
- [ ] Sor: training'den kaç harf çıkarmalıyız?
- [ ] Sor: sonuçların kalitesini nasıl ölçmeliyiz?
- [ ] Sor: generation sırasında girdi olarak örnek resim vermek uygun mu?
- [ ] Hocanın önerilerini "Notlar" bölümüne yaz

## Bölüm 3: One-shot GAN (görüşmeden sonra)

- [ ] Seçilen harfleri training'den çıkar
- [ ] Generator: örnek resim + noise
- [ ] Discriminator: resim real mi ve örnekle aynı harf mi?
- [ ] Modeli eğit, çıkarılan harflerle test et
- [ ] Her denemenin sonucunu sakla

## Bölüm 4: Birleştirme ve teslim

- [ ] Hücreleri sırayla `gan.ipynb` içine kopyala: giriş ve veri (zaten var), bölüm 1, 2, 3, karşılaştırma
- [ ] Tekrar eden kurulum ve veri hücrelerini bir kez bırak
- [ ] Teslimde `common.py` dosyasını da gönder
- [ ] Küçük bir **classifier** ile üretilen harfleri kontrol et
- [ ] Modelleri bir tabloda karşılaştır, iyi ve kötü örnekleri göster
- [ ] **Conclusion** yaz
- [ ] Baştan **Run All** yap, hata olmadığını kontrol et
- [ ] İki öğrenci numarasını ekle, bir kişi göndersin

## Git ile birlikte çalışma

- Herkes **sadece kendi notebook'unu** değiştirir.
- Çalışmaya başlarken: `git pull`
- Bitince (örnek, bölüm 2):

```
git add part2_conditional_gan.ipynb
git commit -m "Update part 2"
git pull
git push
```

- `PLAN.md` dosyasını aynı anda düzenlemeyelim.

## Kurulum

1. GPU'lu PyTorch: `pip install torch torchvision --index-url https://download.pytorch.org/whl/cu126` (NVIDIA yoksa `pip install torch torchvision`)
2. `pip install matplotlib ipykernel`
3. VS Code'da PyTorch kurulu Python **kernel**'ini seç.
4. Veri ilk çalıştırmada `data/` klasörüne iner (git'e eklenmiyor).

## Yapılanlar

- [x] PyTorch kurulumu, veri indirme
- [x] `gan.ipynb`: veriyi yükleme, harfleri gösterme, yan/aynalı resim sorununu **transpose** ile düzeltme

## Notlar
