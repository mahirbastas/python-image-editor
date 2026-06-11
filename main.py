import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk, ImageOps, ImageFilter, ImageEnhance

class imageEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Fotoğraf Düzenleyici")
        self.root.geometry("800x750")

        self.orijinal_img = None
        self.edited_img = None

        # --- Arayüz Elemanları ---
        
        self.buton_cercevesi = tk.Frame(self.root)
        self.buton_cercevesi.pack(pady=10)

        # 1. Satır: Temel İşlemler
        self.btn_ac = tk.Button(self.buton_cercevesi, text="Resim Aç", command=self.resim_ac, bg="lightblue")
        self.btn_ac.grid(row=0, column=0, padx=5, pady=5)

        self.btn_kaydet = tk.Button(self.buton_cercevesi, text="Kaydet", command=self.resim_kaydet, bg="lightgreen")
        self.btn_kaydet.grid(row=0, column=1, padx=5, pady=5)

        # 2. Satır: Filtreler ve Ayarlar
        self.btn_sb = tk.Button(self.buton_cercevesi, text="Siyah Beyaz", command=self.siyah_beyaz_yap)
        self.btn_sb.grid(row=1, column=0, padx=5, pady=5)

        self.btn_dondur = tk.Button(self.buton_cercevesi, text="90 Derece Döndür", command=self.resim_dondur)
        self.btn_dondur.grid(row=1, column=1, padx=5, pady=5)

        self.btn_bulanikk = tk.Button(self.buton_cercevesi, text="Bulanıklaştır", command=self.bulaniklarsitir)
        self.btn_bulanikk.grid(row=1, column=2, padx=5, pady=5)

        self.btn_parlaklik = tk.Button(self.buton_cercevesi, text="Parlaklığı Artır", command=self.parlaklik_artir)
        self.btn_parlaklik.grid(row=1, column=3, padx=5, pady=5)

        # 3. Satır: Yakınlaştırma / Uzaklaştırma (YENİ)
        self.btn_yakinlastir = tk.Button(self.buton_cercevesi, text="Yakınlaştır (+)", command=self.yakinlastir, bg="lightyellow")
        self.btn_yakinlastir.grid(row=2, column=1, padx=5, pady=5)

        self.btn_uzaklastir = tk.Button(self.buton_cercevesi, text="Uzaklaştır (-)", command=self.uzaklastir, bg="lightyellow")
        self.btn_uzaklastir.grid(row=2, column=2, padx=5, pady=5)

        # Resmi Gösterme Alanı
        self.resim_etiketi = tk.Label(self.root)
        self.resim_etiketi.pack(pady=10)

    # --- Temel Fonksiyonlar ---

    def resim_ac(self):
        dosya_yolu = filedialog.askopenfilename(
            filetypes=[("Resim Dosyaları", "*.jpg *.jpeg *.png *.bmp")]
        )
        if dosya_yolu:
            self.orijinal_img = Image.open(dosya_yolu)
            
            # YENİ MANTIK: Çok büyük resimler ekranı taşırmasın diye 
            # sadece ilk açılışta bir kere makul bir boyuta küçültüyoruz.
            self.orijinal_img.thumbnail((500, 500)) 
            
            self.edited_img = self.orijinal_img.copy()
            self.resim_goster(self.edited_img)

    def resim_goster(self, resim):
        # YENİ MANTIK: Artık her gösterimde thumbnail yapmıyoruz, 
        # böylece zoom yaptığımızda resmin gerçekten büyüdüğünü görebiliyoruz.
        self.tk_resim = ImageTk.PhotoImage(resim)
        self.resim_etiketi.config(image=self.tk_resim)

    def resim_kaydet(self):
        if self.edited_img:
            dosya_yolu = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")]
            )
            if dosya_yolu:
                self.edited_img.save(dosya_yolu)

    # --- Zoom Fonksiyonları (YENİ) ---

    def yakinlastir(self):
        if self.edited_img:
            genislik, yukseklik = self.edited_img.size
            # Boyutları %20 artırıyoruz (1.2 ile çarparak)
            yeni_boyut = (int(genislik * 1.2), int(yukseklik * 1.2))
            
            # Image.Resampling.LANCZOS, resmi büyütürken kalitenin bozulmasını en aza indirir
            self.edited_img = self.edited_img.resize(yeni_boyut, Image.Resampling.LANCZOS)
            self.resim_goster(self.edited_img)

    def uzaklastir(self):
        if self.edited_img:
            genislik, yukseklik = self.edited_img.size
            # Boyutları %20 azaltıyoruz (0.8 ile çarparak)
            yeni_boyut = (int(genislik * 0.8), int(yukseklik * 0.8))
            
            self.edited_img = self.edited_img.resize(yeni_boyut, Image.Resampling.LANCZOS)
            self.resim_goster(self.edited_img)

    # --- Diğer Filtreler ---
    def siyah_beyaz_yap(self):
        if self.edited_img:
            self.edited_img = ImageOps.grayscale(self.edited_img)
            self.resim_goster(self.edited_img)

    def resim_dondur(self):
        if self.edited_img:
            self.edited_img = self.edited_img.rotate(90, expand=True)
            self.resim_goster(self.edited_img)

    def bulaniklarsitir(self):
        if self.edited_img:
            self.edited_img = self.edited_img.filter(ImageFilter.BLUR)
            self.resim_goster(self.edited_img)

    def parlaklik_artir(self):
        if self.edited_img:
            artirici = ImageEnhance.Brightness(self.edited_img)
            self.edited_img = artirici.enhance(1.2)
            self.resim_goster(self.edited_img)

if __name__ == "__main__":
    pencere = tk.Tk()
    uygulama = imageEditor(pencere)
    pencere.mainloop()