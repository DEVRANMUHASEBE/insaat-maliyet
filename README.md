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
