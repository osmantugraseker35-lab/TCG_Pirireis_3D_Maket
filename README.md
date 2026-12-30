# TCG PİRİREİS (S-330) – 1:350 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Kişisel, hayran yapımı bir maket çalışmasıdır. Deniz Kuvvetleri, SSB, Gölcük Tersanesi, STM, TKMS veya başka bir kurumla bağlantısı yoktur.
> Gerçek geminin birebir kopyası değildir. Teknik veri veya referans olarak kullanılmamalıdır.

REİS sınıfının (Type 214TN) ilk denizaltısı TCG PİRİREİS'in yalnız dış görünüşünü gösteren, durağan sergi maketi.
Tam teknedir, su hattı modeli değildir. Gemi 24 Ağustos 2024'te hizmete girdi
([Wikipedia: Reis-class submarine](https://en.wikipedia.org/wiki/Reis-class_submarine)).

![ön çapraz](render_on_capraz.png)

## Ölçüler (1:350)

| | Gerçek | Maket |
|---|---|---|
| Boy | 68,35 m | 195,3 mm |
| Gövde çapı | 6,3 m | 18 mm |
| Omurgadan yelken üstüne | 13,1 m | 37,4 mm |
| Kıç yatay dümenlerin uçtan uca eni | yayınlanmadı | yaklaşık 25 mm |

Standla birlikte toplam yükseklik yaklaşık 63 mm, stand 118 × 36 mm.
Boy ve çap: Wikipedia (sınıf sayfası). Yükseklik: [DefenceTurk](https://www.defenceturk.net/piri-reis-denizaltisi-deniz-denemelerine-basladi), aynı sayfa boyu 67,6 m verir; makette 68,35 m kullanıldı.
Yelkenin yeri ve biçimi, dümenler, güverte ve diğer bütün oranlar fotoğraflardan göz kararı alındı.

## Parçalar

| Dosya | Parça | Baskı yönü | Boyut X × Y × Z (mm) | Renk önerisi |
|---|---|---|---|---|
| `1_on_govde.stl` | gövdenin ön kısmı | kesit yüzü tablada, burun yukarı | 23 × 18 × 102,9 | siyaha yakın |
| `2_arka_govde.stl` | gövdenin arka kısmı | kesit yüzü tablada, kıç yukarı | 23 × 18 × 62,9 | siyaha yakın |
| `3_kic_dumenleri.stl` | kıç konisi ve dört dümen | arka ucu tablada, pim yukarı | 22,6 × 24,6 × 29,4 | siyaha yakın |
| `4_yelken.stl` | yelken ve direkler | tabanı tablada | 42,6 × 7,8 × 31,1 | siyaha yakın, direkler siyah |
| `5_bas_dumen_iskele.stl` | baş yatay dümen | yatık | 6,6 × 6,9 × 1,2 | siyaha yakın |
| `6_bas_dumen_sancak.stl` | baş yatay dümen | yatık | 6,6 × 6,9 × 1,2 | siyaha yakın |
| `7_pervane.stl` | pervane | kanatlar tablada, pim yukarı | 10,4 × 10,5 × 6,9 | bronz ya da siyah |
| `8_kama.stl` | iki gövde parçasını hizalayan kama | geniş yüzü tablada | 10 × 8,8 × 5,6 | herhangi |
| `9_stand.stl` | iki ayaklı beşik stand | tabanı tablada | 118 × 36 × 15 | siyah ya da ahşap rengi |

## Baskı ayarı

0,4 mm uç, 0,12 mm katman, 3 çevre, %15 dolgu, destek yok.
Gövde parçaları dik basılır. `1_on_govde`, `2_arka_govde` ve `3_kic_dumenleri` için 5 mm kenar (brim) kullanın; kıç parçasının tablaya değen yüzü küçüktür. Yelken tabanının yaklaşık dört katı yükseklikte olduğu için onda da kenar kullanın.
Direkler 1–2,9 mm çapındadır, yelkeni yavaş basın ve ikinci bir parçayla birlikte basarak katmanlara soğuma süresi verin.
En yüksek parça 102,9 mm'dir, en uzun parça 118 mm'lik standdır; bütün parçalar A1 mini ve Ender-3 V3 SE tablasına sığar.
OrcaSlicer ile iki yazıcının profillerinde dilimlendi, "floating" uyarısı çıkmadı. Toplam süre yaklaşık 5 saat, filament yaklaşık 37 g.
Maket henüz basılarak denenmedi. Geçmeler sıkı gelirse pim kenarlarını hafifçe zımparalayın.

## Geçmeler

Boşluk her yanda yaklaşık 0,13 mm, yuva ağızları pahlıdır.

- Gövde kaması ve kıç konisi pimi yamuk kesitlidir, üst kenarı geniştir; ters oturmaz.
- Yelken, güvertedeki 2 mm derin yuvaya oturur. Yuva yelkenin taban biçimindedir, yalnız tek yönde girer ve gövde ek yerini de tutar.
- Baş dümenler yandaki dikdörtgen yuvalara girer. İkisi aynı biçimdedir, yer değiştirebilir.
- Stand pimlerinin biri kare (baş tarafı), biri dikdörtgendir (kıç tarafı); tekne standa ters konamaz.

## Montaj

Önce kuru deneyin, sonra yapıştırın.

1. `8_kama`yı `1_on_govde` arkasındaki yuvaya takın, geniş kenarı üste gelir.
2. `2_arka_govde`yi kamaya geçirin.
3. `3_kic_dumenleri`ni arka gövdeye takın.
4. `7_pervane`yi kıç ucuna takın.
5. `4_yelken`i güvertedeki yuvaya oturtun.
6. İki baş dümeni yanlara takın.
7. Tekneyi standa oturtun (yapıştırmayın).

![parçalar](render_parcalar.png)
![yarım kesit](render_montaj.png)

## Renk

Tekne siyaha yakın, çok koyu gridir. Güvertedeki kaymaz alanlar seçilsin diye biraz daha açık, borda boyunca uzanan şerit, delik ve ağızlar, direkler siyah, baştaki su çekimi işaretleri beyaz boyanır.
STL'de işaretler, şerit ve delikler sığ oyuktur.

Gemide S-330 borda numarası boyalı değil. Bakılan hizmet ve seyir fotoğraflarında numara yalnız iskele köprüsündeki tabelada görünüyor; bu yüzden tekneye yazılmadı, stand üstüne yazıldı.
Törenlerde yelkene ve buruna asılan bayraklar geçicidir, modellenmedi.

## Emin olunmayanlar

- Su altı kısmı yalnız havuz ve hangar fotoğraflarında kısmen görünüyor. Kızak ayakları alt bordayı kapatıyor; yan sonar dizisi gibi bir çıkıntı seçilemediği için yapılmadı.
- Kıç dümenleri artı (+) biçiminde yapıldı. PİRİREİS'in suda çekilmiş fotoğraflarında yalnız üst dümenin ucu görünüyor. Yatay ve alt dümenlerin biçimi, bir tersane fotoğrafındaki uzaktan görünüş ile aynı tasarım ailesinden Type 214 fotoğraflarına dayanıyor.
- Pervane temsilidir. Gerçek geminin pervanesinden ölçülüp kopyalanmadı; yedi orak biçimli, hafif burulmuş kanat ve konik göbekten oluşan genel bir denizaltı pervanesi desteksiz basılacak şekilde çizildi.
- Kıç konisi, pervaneyle arada kısa bir boşluk kalsın diye dümenlerle birlikte yaklaşık 2 mm uzun tutuldu; toplam boy değişmedi.
- Yelkenin, baş dümenlerin yeri ve boyu perspektifli fotoğraflardan tahmin edildi; birkaç metrelik hata olabilir.
- Dört direğin sayısı, boyu ve kalınlığı seyir fotoğraflarına göre yaklaşıktır. Hangisinin periskop veya anten olduğu ayırt edilmedi.
- Güvertedeki kapakların, babaların, delik gruplarının ve sac ek yerlerinin sayısı ve yeri yaklaşıktır.
- Kıç üstündeki iki yarık ile baştaki yuvarlak ağız fotoğraflarda görüldü, ölçüleri tahmindir.
- Type 214 (Yunan ve Güney Kore gemileri) fotoğrafları yalnız genel siluet ve kıç düzeni için kullanıldı.

## Yeniden üretme

```
python pirireis.py .
blender --background --factory-startup --python pirireis_blender.py -- .
```
Gereken: Python 3, `manifold3d`, `numpy`, `matplotlib`, Blender 4.2 veya üstü. Yazılar Arial Bold ile üretilir; kod yazı tipini Windows yazı tipi klasöründe arar.

## Klasörler

- `renksiz_STL/` baskı dosyaları
- `renkli_OBJ/`, `renkli_GLB/` renkli modeller (`0_pirireis_tamami` ve parça parça, montaj konumunda)
- `pirireis.py`, `pirireis_blender.py` modeli ve görselleri üreten kodlar
- `pirireis.blend`, `render_*.png`

## Fotoğraf kaynakları

Yalnız görünüşe bakıldı; buradaki dosyalarda bu kaynaklara ait görsel veya model yoktur.

Doğrudan açılanlar:
- https://commons.wikimedia.org/wiki/File:Tcg-pirireis.jpg (yandan oranların kontrolü: yelken boyu, yüksekliği ve yeri)
- https://www.navalnews.com/naval-news/2021/03/turkey-floats-out-its-first-aip-submarine-piri-reis/ (havuzdan ilk çıkış, iki fotoğraf)

DuckDuckGo görsel aramasında küçük resim olarak görülenler (asıl sayfalar açılmadı):
- TGRT Haber, "MSB'den denizaltı Piri Reis paylaşımı" (seyir testi, önden ve çaprazdan havadan)
- MilDefIn, "TCG Pirireis göreve başladı" ve SavunmaTR, "TCG PİRİREİS Denizaltı Özellikleri" (tören ve seyir)
- Murat Reis ve Hızır Reis denize indirme ve havuza çekme haberleri (aynı sınıf, borda ve havuz görünüşleri)
- Type 214 havuz, denize indirme ve maket fotoğrafları

Kullanılan aramalar: "TCG Pirireis S-330 denizaltı", "Pirireis denizaltı seyir testi havadan", "Muratreis OR Hızırreis denizaltı denize indirildi havuz kıç", "Type 214 submarine dry dock stern rudders".

## Lisans

Kod MIT (`LICENSE`), modeller, görseller ve belgeler CC BY 4.0 (`LICENSE-MODELS`).
