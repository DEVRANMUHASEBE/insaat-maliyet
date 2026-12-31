# Devran İnşaat Excel Hazırlayıcı

Bloklara göre bağımsız bölümleri numaralandırır ve tek sekmeli bir Excel şablonu üretir. Excel dosyası tarayıcıda oluşur. Uygulama form verilerini sunucuya göndermez.

## GitHub Pages

1. GitHub’da bir depo açın. Örnek depo adı `devran-insaat`.
2. ZIP dosyasını bilgisayarınızda açın. İçindeki dosyaları **Add file → Upload files** ile deponun ana dizinine yükleyip **Commit changes** seçin. `index.html` doğrudan ana dizinde görünmelidir.
3. **Settings → Pages → Build and deployment** bölümünde **Deploy from a branch** seçin.
4. **main** dalını ve **/(root)** klasörünü seçip **Save** düğmesine basın. Dalınız farklıysa dosyaların bulunduğu dalı seçin.
5. Yayın tamamlandığında **Settings → Pages** bölümünde görünen site bağlantısını açın.

GitHub Pages için yalnızca `index.html` yeterlidir. Sayfa giriş parolası içermez. Müşteri bilgilerini ve doldurulmuş Excel dosyalarını depoya yüklemeyin.

[GitHub Pages yayın ayarları](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Streamlit seçeneği

Aynı depodaki `app.py`, `requirements.txt` ve `index.html` dosyalarını birlikte kullanın. Streamlit Community Cloud giriş dosyası olarak `app.py` seçin. Bilgisayarda çalıştırmak için proje dizininde aşağıdaki komutları kullanın.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Kullanım

- Örnek olarak A, B ve C blokları için 36, 32 ve 2 bölüm gelir. Her projede değerleri değiştirebilirsiniz.
- Her blokta numaralandırma 1’den başlar. Tek binada ad alanı varsayılan olarak gizlenir. İsterseniz “Tek binada blok adı göster” seçeneğini işaretleyin. Blok adları A sütununda birleştirilip ortalanır. B–Q sütunlarındaki tabloyu bloklar arasında sıralamayın. Satır eklediğinizde blok sınırlarını kontrol edin. Farklı türler içeren bloklarda Karma seçin.
- **Excel’i indir** düğmesi her seferinde yeni bir şablon üretir. Var olan dolu dosyayı güncellemez.
- Toplam maliyeti, brüt ve net alanları, arsa sahibi payını ve satış bilgilerini Excel’de doldurun. Paylar brüt alandan hesaplanır. Arsa faturası için her bölümün arsa maliyetine %10 eklenir, sonra en yakın 100 TL’ye yuvarlanır.
- İnternetsiz kullanım için `index.html` dosyasını bilgisayara indirip tarayıcıda açın.

## M² cetveli ile otomatik hesap

Mevcut kurulumda sadece `index.html` dosyasını güncelleyin. Ek bir sunucu veya API anahtarı gerekmez. Güncel Chrome veya Edge kullanın.

1. **M² cetveli ile otomatik hesap** düğmesine basın. Aynı projeye ait dosyaları tek seçimde ekleyin. Tek Excel’deki bloklar da ayrı okunabilir.
2. Dosya adı veya cetvel başlığından alınan ada/parsel bilgisini kontrol edin. Birden fazla proje algılanırsa listeden seçip ayrı ayrı indirin. Proje kodu bulunmayan farklı projeleri birlikte yüklemeyin.
3. Önizlemede blok, bölüm no, tür, brüt ve net alanı kontrol edin. Aynı bloktaki tekrarlı numaraları düzeltin. TİCARET gibi belirsiz türleri kendiniz seçin.
4. Açık alan hariç ibaresi yoksa balkonların net alana dahil olmadığını mimardan doğrulayın. Toplamlar farklıysa önce hatalı satırları düzeltin. Kontrol edilmeden onay vermeyin.
5. **Maliyet Excel’ini indir** düğmesine basın. Maliyet ve arsa sahibi oranlarını Excel’de doldurun. Cetveldeki tapu arsa payı, arsa sahibi ile müteahhit arasındaki paylaşım oranı olarak kullanılmaz.

Brüt m², ortak alanlar ve varsa kat boşlukları dahil toplam yapı inşaat alanıdır. Açık alan hariç net m² tercih edilir. Cetveldeki ham sayılar korunur ve iki basamakla gösterilir. Mimarın yazdığı toplamlarla karşılaştırma iki ondalık basamakta yapılır.

Okuyucu, örneklerdeki D.NO / TOPLAM, METREKARE CETVELİ ve metin içeren mahal listesi düzenlerine göre tasarlandı. Her mimari tablo düzeni desteklenmez. Desteklenmeyen tarama, parola korumalı belge veya bazı eski XLS türlerinde dosyayı düzenlenebilir XLSX olarak tekrar kaydedin. Excel formüllerinin kayıtlı sonuçları kullanılır. Formül sonuçları eksikse Excel’de hesaplatıp kaydedin. PDF için dosya sınırı 100 MB, Excel için 25 MB, PDF sınırı 40 sayfa, seçim başına en fazla 10.000 bölümdür.

## Bileşenler

PDF.js 5.6.205 (Mozilla Foundation) çekirdeği ve işleyicisi orijinal haliyle sıkıştırılarak HTML içine dahil edildi. Apache 2.0 lisansı HTML dosyasının içindeki pdfLicense öğesinde yer alır. Örnek mükellef belgeleri pakete dahil edilmemiştir.

PDF’de net m² eksikse uygulama uyarı gösterir. Eksik hücreler boş kalır. Tüm net alanlar girilince Excel net toplamı hesaplar. Brüt alan toplamı farklıysa indirmeden önce satırları kontrol edip onaylayın.

Tarama desteği, yan yana iki bloklu A3 konut cetvelinin örnek düzeniyle sınırlıdır. Sayfanın tek görsel olması, dikey yönde ve yaklaşık 300 dpi çözünürlükte olması gerekir. Okuyucu solda A, sağda B blok ve konut türü varsayar. Başlıkları otomatik tanımaz. Rakamlar tarayıcıda yerel olarak tanınır. İndirmeden önce tüm değerleri, blok adlarını ve türleri asıl belgeyle karşılaştırın.
