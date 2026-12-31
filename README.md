[English](#english) · [Türkçe](#turkce)

![ön çapraz](render_on_capraz.png)

![parçalar](render_parcalar.png)
![yarım kesit](render_montaj.png)

<a id="english"></a>

# TCG PİRİREİS (S-330) – 1:350 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

> **Warning:** This is a personal, fan-made model project. It is not connected with the Naval Forces, SSB, Gölcük Shipyard, STM, TKMS or any other organisation.
> It is not an exact copy of the real ship. Do not use it as technical data or reference.

A static display model showing only the exterior of TCG PİRİREİS, the first submarine of the REİS class (Type 214TN).
It is a full hull, not a waterline model. The boat entered service on 24 August 2024
([Wikipedia: Reis-class submarine](https://en.wikipedia.org/wiki/Reis-class_submarine)).

## Size (1:350)

| | Real | Model |
|---|---|---|
| Length | 68.35 m | 195.3 mm |
| Hull diameter | 6.3 m | 18 mm |
| Keel to top of sail | 13.1 m | 37.4 mm |
| Tip-to-tip width of the stern horizontal planes | not published | about 25 mm |

Total height with the stand is about 63 mm, stand 118 × 36 mm.
Length and diameter: Wikipedia (class page). Height: [DefenceTurk](https://www.defenceturk.net/piri-reis-denizaltisi-deniz-denemelerine-basladi); the same page gives the length as 67.6 m, and 68.35 m was used for the model.
The position and shape of the sail, the planes, the deck and all other proportions were taken by eye from photos.

## Parts

| File | Part | Print orientation | Size X × Y × Z (mm) | Suggested colour |
|---|---|---|---|---|
| `1_on_govde.stl` | front section of the hull | cut face on the bed, nose up | 23 × 18 × 102.9 | near black |
| `2_arka_govde.stl` | rear section of the hull | cut face on the bed, stern up | 23 × 18 × 62.9 | near black |
| `3_kic_dumenleri.stl` | stern cone and four planes | rear end on the bed, pin up | 22.6 × 24.6 × 29.4 | near black |
| `4_yelken.stl` | sail and masts | base on the bed | 42.6 × 7.8 × 31.1 | near black, masts black |
| `5_bas_dumen_iskele.stl` | forward hydroplane | lying down | 6.6 × 6.9 × 1.2 | near black |
| `6_bas_dumen_sancak.stl` | forward hydroplane | lying down | 6.6 × 6.9 × 1.2 | near black |
| `7_pervane.stl` | propeller | blades on the bed, pin up | 10.4 × 10.5 × 6.9 | bronze or black |
| `8_kama.stl` | key that aligns the two hull parts | wide face on the bed | 10 × 8.8 × 5.6 | any |
| `9_stand.stl` | two-legged cradle stand | base on the bed | 118 × 36 × 15 | black or wood colour |

## Print settings

0.4 mm nozzle, 0.12 mm layers, 3 perimeters, 15% infill, no supports.
The hull parts print upright. Use a 5 mm brim for `1_on_govde`, `2_arka_govde` and `3_kic_dumenleri`; the stern part has a small face on the bed. The sail is about four times as tall as its base, so use a brim on it too.
The masts are 1–2.9 mm in diameter; print the sail slowly and print it together with a second part to give the layers cooling time.
The tallest part is 102.9 mm, the longest is the 118 mm stand; all parts fit the A1 mini and Ender-3 V3 SE beds.
Sliced in OrcaSlicer with both printers' profiles, with no "floating" warning. Total time about 5 hours, filament about 37 g.
The model has not been test printed yet. If joints are tight, sand the pin edges lightly.

## Joints

Clearance is about 0.13 mm on each side, socket mouths are chamfered.

- The hull key and stern cone pin have a trapezoid section with a wide top edge; they do not sit upside down.
- The sail seats in a 2 mm deep recess in the deck. The recess has the shape of the sail base, fits one way only and also holds the hull joint.
- The forward planes go into rectangular slots on the sides. The two have the same shape and can be swapped.
- One stand pin is square (bow side), one rectangular (stern side); the boat cannot be put on the stand backwards.

## Assembly

Dry fit first, then glue.

1. Fit `8_kama` into the slot at the back of `1_on_govde`, wide edge on top.
2. Put `2_arka_govde` onto the key.
3. Fit `3_kic_dumenleri` to the rear hull.
4. Fit `7_pervane` to the stern end.
5. Seat `4_yelken` in the recess on the deck.
6. Fit the two forward planes on the sides.
7. Seat the boat on the stand (do not glue).

## Colour

Paint the boat a very dark grey, near black. The non-slip areas on the deck slightly lighter so they stand out, the strip along the side, the holes and openings and the masts black, the draught marks at the bow white.
In the STL the marks, strip and holes are shallow recesses.

The S-330 pennant number is not painted on the boat. In the service and sea trial photos examined, the number appears only on the sign on the port gangway; so it was not written on the hull, it was written on the stand.
Flags hung on the sail and nose at ceremonies are temporary and were not modelled.

## Uncertainties

- The underwater part is only partly visible in dry dock and hangar photos. The keel blocks cover the lower sides; no protrusion like a flank sonar array could be made out, so none was made.
- The stern planes were made in a plus (+) shape. In photos of PİRİREİS in the water only the tip of the upper plane is visible. The shape of the horizontal and lower planes rests on a distant view in a shipyard photo and photos of Type 214 boats of the same design family.
- The propeller is representative. It was not measured or copied from the real boat's propeller; a generic submarine propeller of seven sickle-shaped, slightly twisted blades and a conical hub was drawn to print without supports.
- The stern cone together with the planes was made about 2 mm longer to leave a short gap to the propeller; the overall length did not change.
- The position and length of the sail and forward planes were estimated from photos with perspective; there may be an error of a few metres.
- The number, length and thickness of the four masts are approximate from sea trial photos. It was not determined which is a periscope or antenna.
- The number and position of deck hatches, bollards, hole groups and plate seams are approximate.
- The two slits on top of the stern and the round opening at the bow were seen in photos; their sizes are guesses.
- Photos of Type 214 (Greek and South Korean boats) were used only for the general silhouette and stern layout.

## Regenerating

```
python pirireis.py .
blender --background --factory-startup --python pirireis_blender.py -- .
```
Requirements: Python 3, `manifold3d`, `numpy`, `matplotlib`, Blender 4.2 or later. Lettering is made with Arial Bold; the code looks for the font in the Windows fonts folder.

## Folders

- `renksiz_STL/` print files
- `renkli_OBJ/`, `renkli_GLB/` colour models (`0_pirireis_tamami` and part by part, in assembled position)
- `pirireis.py`, `pirireis_blender.py` code that generates the model and images
- `pirireis.blend`, `render_*.png`

## Photo sources

The sources were viewed for appearance only; the files here contain no images or models from them.

Opened directly:
- https://commons.wikimedia.org/wiki/File:Tcg-pirireis.jpg (check of side proportions: sail length, height and position)
- https://www.navalnews.com/naval-news/2021/03/turkey-floats-out-its-first-aip-submarine-piri-reis/ (first exit from the dock, two photos)

Seen as thumbnails in DuckDuckGo image search (the source pages were not opened):
- TGRT Haber, "MSB'den denizaltı Piri Reis paylaşımı" (sea trial, from the front and diagonally from the air)
- MilDefIn, "TCG Pirireis göreve başladı" and SavunmaTR, "TCG PİRİREİS Denizaltı Özellikleri" (ceremony and sea trial)
- News of the launch and docking of Murat Reis and Hızır Reis (same class, side and dock views)
- Type 214 dock, launch and model photos

Searches used: "TCG Pirireis S-330 denizaltı", "Pirireis denizaltı seyir testi havadan", "Muratreis OR Hızırreis denizaltı denize indirildi havuz kıç", "Type 214 submarine dry dock stern rudders".

## License

Code is MIT (`LICENSE`), models, images and documents are CC BY 4.0 (`LICENSE-MODELS`).

---

<a id="turkce"></a>

# TCG PİRİREİS (S-330) – 1:350 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Kişisel, hayran yapımı bir maket çalışmasıdır. Deniz Kuvvetleri, SSB, Gölcük Tersanesi, STM, TKMS veya başka bir kurumla bağlantısı yoktur.
> Gerçek geminin birebir kopyası değildir. Teknik veri veya referans olarak kullanılmamalıdır.

REİS sınıfının (Type 214TN) ilk denizaltısı TCG PİRİREİS'in yalnız dış görünüşünü gösteren, durağan sergi maketi.
Tam teknedir, su hattı modeli değildir. Gemi 24 Ağustos 2024'te hizmete girdi
([Wikipedia: Reis-class submarine](https://en.wikipedia.org/wiki/Reis-class_submarine)).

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
