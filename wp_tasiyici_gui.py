import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import os

class WaypointTasiyiciGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Waypoint Taşıyıcı")
        self.root.geometry("800x700")
        self.root.resizable(True, True)
        self.root.minsize(600, 500)  # Minimum boyut
        
        # Stil ayarları
        self.setup_styles()
        
        # Ana frame
        self.main_frame = ttk.Frame(root, padding="20")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # İmza alanı (sol üst)
        self.signature_frame = ttk.Frame(self.main_frame)
        self.signature_frame.grid(row=0, column=0, sticky=(tk.W, tk.N), pady=(0, 10))
        
        self.name_label = ttk.Label(
            self.signature_frame, 
            text="Hüseyin Güngör", 
            font=("Arial", 10, "bold"),
            foreground="#2E7D32"
        )
        self.name_label.grid(row=0, column=0, sticky=tk.W)
        
        self.team_label = ttk.Label(
            self.signature_frame, 
            text="Greylag İHA Takımı", 
            font=("Arial", 8),
            foreground="#666666"
        )
        self.team_label.grid(row=1, column=0, sticky=tk.W)
        
        # Başlık
        self.title_label = ttk.Label(
            self.main_frame, 
            text="Waypoint Taşıyıcı", 
            font=("Arial", 18, "bold")
        )
        self.title_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))
        
        # Alt başlık
        self.subtitle_label = ttk.Label(
            self.main_frame, 
            text="Uçuş planınızı yeni koordinatlara taşıyın", 
            font=("Arial", 10)
        )
        self.subtitle_label.grid(row=2, column=0, columnspan=2, pady=(0, 30))
        
        # Dosya seçimi bölümü
        self.file_frame = ttk.LabelFrame(self.main_frame, text="1. Waypoint Dosyası Seçin", padding="15")
        self.file_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        self.input_file_path = tk.StringVar()
        self.input_file_entry = ttk.Entry(
            self.file_frame, 
            textvariable=self.input_file_path, 
            width=50,
            font=("Arial", 10)
        )
        self.input_file_entry.grid(row=0, column=0, padx=(0, 10), sticky=(tk.W, tk.E))
        
        self.browse_button = ttk.Button(
            self.file_frame, 
            text="Dosya Seç", 
            command=self.browse_input_file
        )
        self.browse_button.grid(row=0, column=1)
        
        # Koordinat girişi bölümü
        self.coord_frame = ttk.LabelFrame(self.main_frame, text="2. Yeni Kalkış Koordinatları", padding="15")
        self.coord_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Enlem
        ttk.Label(self.coord_frame, text="Enlem (Latitude):", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.lat_var = tk.StringVar()
        self.lat_entry = ttk.Entry(
            self.coord_frame, 
            textvariable=self.lat_var, 
            width=20,
            font=("Arial", 10)
        )
        self.lat_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # Boylam
        ttk.Label(self.coord_frame, text="Boylam (Longitude):", font=("Arial", 10, "bold")).grid(row=0, column=1, sticky=tk.W, pady=(0, 5))
        self.lon_var = tk.StringVar()
        self.lon_entry = ttk.Entry(
            self.coord_frame, 
            textvariable=self.lon_var, 
            width=20,
            font=("Arial", 10)
        )
        self.lon_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # Örnek koordinatlar
        example_label = ttk.Label(
            self.coord_frame, 
            text="Örnek: 41.1577117, 28.5810077", 
            font=("Arial", 9), 
            foreground="gray"
        )
        example_label.grid(row=2, column=0, columnspan=2, pady=(0, 10))
        
        # Çıkış dosyası bölümü
        self.output_frame = ttk.LabelFrame(self.main_frame, text="3. Çıkış Dosyası", padding="15")
        self.output_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        self.output_file_path = tk.StringVar()
        self.output_file_entry = ttk.Entry(
            self.output_frame, 
            textvariable=self.output_file_path, 
            width=50,
            font=("Arial", 10)
        )
        self.output_file_entry.grid(row=0, column=0, padx=(0, 10), sticky=(tk.W, tk.E))
        
        self.save_as_button = ttk.Button(
            self.output_frame, 
            text="Gözat", 
            command=self.browse_output_file
        )
        self.save_as_button.grid(row=0, column=1)
        
        # İşlem butonu
        self.process_button = tk.Button(
            self.main_frame, 
            text="🚀 Waypoint'leri Taşı", 
            command=self.process_waypoints,
            font=("Arial", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            height=2,
            width=20
        )
        self.process_button.grid(row=6, column=0, columnspan=2, pady=20, sticky=(tk.W, tk.E))
        
        
        # İşlem durumu göstergesi
        self.status_label = ttk.Label(
            self.main_frame, 
            text="Hazır", 
            font=("Arial", 10),
            foreground="green"
        )
        self.status_label.grid(row=7, column=0, columnspan=2, pady=(0, 10))
        
        # Sonuç alanı
        self.result_frame = ttk.LabelFrame(self.main_frame, text="Sonuç", padding="15")
        self.result_frame.grid(row=8, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        self.result_text = tk.Text(
            self.result_frame, 
            height=8, 
            width=70, 
            font=("Consolas", 9),
            wrap=tk.WORD
        )
        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(self.result_frame, orient="vertical", command=self.result_text.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.result_text.configure(yscrollcommand=scrollbar.set)
        
        # Grid ağırlıkları - tam ekran için
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(0, weight=1)
        self.main_frame.rowconfigure(8, weight=1)  # Sonuç alanı genişlesin
        self.file_frame.columnconfigure(0, weight=1)
        self.coord_frame.columnconfigure(0, weight=1)
        self.coord_frame.columnconfigure(1, weight=1)
        self.output_frame.columnconfigure(0, weight=1)
        self.result_frame.columnconfigure(0, weight=1)
        self.result_frame.rowconfigure(0, weight=1)
        
    def setup_styles(self):
        """GUI stillerini ayarla"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Accent buton stili
        style.configure("Accent.TButton", 
                       font=("Arial", 11, "bold"),
                       padding=(20, 10))
        
        # LabelFrame stili
        style.configure("TLabelframe", 
                       font=("Arial", 10, "bold"))
        
    def browse_input_file(self):
        """Giriş dosyası seç"""
        file_path = filedialog.askopenfilename(
            title="Waypoint Dosyası Seçin",
            filetypes=[("Waypoint files", "*.waypoints"), ("All files", "*.*")]
        )
        if file_path:
            self.input_file_path.set(file_path)
            # Otomatik çıkış dosyası adı öner
            input_path = Path(file_path)
            output_name = input_path.stem + "_Yeni" + input_path.suffix
            output_path = input_path.parent / output_name
            self.output_file_path.set(str(output_path))
    
    def browse_output_file(self):
        """Çıkış dosyası seç"""
        # Eğer zaten bir dosya yolu varsa, o dizini kullan
        current_path = self.output_file_path.get()
        if current_path:
            initial_dir = os.path.dirname(current_path)
            initial_file = os.path.basename(current_path)
        else:
            # Eğer giriş dosyası seçilmişse, o dizini kullan
            input_path = self.input_file_path.get()
            if input_path:
                initial_dir = os.path.dirname(input_path)
                input_name = os.path.splitext(os.path.basename(input_path))[0]
                initial_file = f"{input_name}_Yeni.waypoints"
            else:
                initial_dir = ""
                initial_file = "yeni_waypoint.waypoints"
        
        file_path = filedialog.asksaveasfilename(
            title="Yeni Waypoint Dosyasını Kaydet",
            initialdir=initial_dir,
            initialfile=initial_file,
            defaultextension=".waypoints",
            filetypes=[("Waypoint files", "*.waypoints"), ("All files", "*.*")]
        )
        if file_path:
            self.output_file_path.set(file_path)
    
    def validate_inputs(self):
        """Girişleri doğrula"""
        if not self.input_file_path.get():
            messagebox.showerror("Hata", "Lütfen bir waypoint dosyası seçin.")
            return False
            
        if not os.path.exists(self.input_file_path.get()):
            messagebox.showerror("Hata", "Seçilen dosya bulunamadı.")
            return False
            
        try:
            lat = float(self.lat_var.get())
            lon = float(self.lon_var.get())
            
            if not (-90 <= lat <= 90):
                messagebox.showerror("Hata", "Enlem değeri -90 ile 90 arasında olmalıdır.")
                return False
                
            if not (-180 <= lon <= 180):
                messagebox.showerror("Hata", "Boylam değeri -180 ile 180 arasında olmalıdır.")
                return False
                
        except ValueError:
            messagebox.showerror("Hata", "Koordinat değerleri geçerli sayılar olmalıdır.")
            return False
            
        if not self.output_file_path.get():
            messagebox.showerror("Hata", "Lütfen çıkış dosyası yolunu belirtin.")
            return False
            
        return True
    
    def process_waypoints(self):
        """Waypoint'leri işle"""
        if not self.validate_inputs():
            return
            
        try:
            # Durum göstergesini güncelle
            self.status_label.config(text="İşleniyor...", foreground="orange")
            self.process_button.config(state="disabled")
            self.root.update()
            
            # Girişleri al
            input_path = Path(self.input_file_path.get())
            output_path = Path(self.output_file_path.get())
            new_lat = float(self.lat_var.get())
            new_lon = float(self.lon_var.get())
            
            # Sonuç alanını temizle
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, "🔄 Waypoint'ler işleniyor...\n")
            self.root.update()
            
            # Dosyayı oku
            with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
                lines = f.readlines()
            
            # Kalkış waypoint'i bul
            takeoff_idx = None
            takeoff_lat = None
            takeoff_lon = None
            takeoff_line_no = None
            
            # Önce komut 22'yi ara
            for i, line in enumerate(lines):
                parts = line.strip().split('\t')
                if len(parts) >= 12:
                    try:
                        cmd = int(parts[3])
                    except ValueError:
                        cmd = None
                    if cmd == 22 and takeoff_idx is None:
                        takeoff_idx = int(parts[0])
                        takeoff_lat = float(parts[8])
                        takeoff_lon = float(parts[9])
                        takeoff_line_no = i
                        break
            
            # Eğer komut 22 bulunamadıysa index=1 olanı al
            if takeoff_lat is None:
                for i, line in enumerate(lines):
                    parts = line.strip().split('\t')
                    if len(parts) >= 12:
                        try:
                            idx = int(parts[0])
                        except ValueError:
                            continue
                        if idx == 1:
                            takeoff_idx = idx
                            takeoff_lat = float(parts[8])
                            takeoff_lon = float(parts[9])
                            takeoff_line_no = i
                            break
            
            if takeoff_lat is None:
                raise RuntimeError("Kalkış waypoint'i bulunamadı. Dosya formatı beklenenden farklı.")
            
            # Delta hesapla
            delta_lat = new_lat - takeoff_lat
            delta_lon = new_lon - takeoff_lon
            
            # Tüm waypointleri kaydır
            new_lines = lines.copy()
            waypoint_count = 0
            
            for i, line in enumerate(lines):
                parts = line.strip().split('\t')
                if len(parts) >= 12:
                    try:
                        lat = float(parts[8])
                        lon = float(parts[9])
                    except ValueError:
                        continue
                    new_lat_i = lat + delta_lat
                    new_lon_i = lon + delta_lon
                    parts[8] = f"{new_lat_i:.8f}"
                    parts[9] = f"{new_lon_i:.8f}"
                    new_lines[i] = '\t'.join(parts) + '\n'
                    waypoint_count += 1
            
            # Debug: Çıkış yolu bilgisi
            self.result_text.insert(tk.END, f"📁 Çıkış yolu: {output_path}\n")
            self.result_text.insert(tk.END, f"📁 Dizin: {output_path.parent}\n")
            self.result_text.insert(tk.END, f"📁 Mutlak yol: {output_path.absolute()}\n")
            self.result_text.insert(tk.END, f"📊 İşlenecek satır sayısı: {len(new_lines)}\n")
            self.root.update()
            
            # Çıkış dizinini oluştur (eğer yoksa)
            try:
                output_path.parent.mkdir(parents=True, exist_ok=True)
                self.result_text.insert(tk.END, f"✅ Dizin oluşturuldu: {output_path.parent}\n")
            except Exception as e:
                self.result_text.insert(tk.END, f"❌ Dizin oluşturma hatası: {e}\n")
                raise
            self.root.update()
            
            # Yeni dosyaya yaz - basit ve güvenli yöntem
            try:
                self.result_text.insert(tk.END, f"🔄 Dosya yazılıyor: {output_path}\n")
                self.root.update()
                
                # Eğer hedef dosya varsa sil
                if output_path.exists():
                    output_path.unlink()
                    self.result_text.insert(tk.END, f"🗑️ Eski dosya silindi\n")
                
                # Dosyayı doğrudan yaz
                with open(output_path, "w", encoding="utf-8") as f:
                    for line in new_lines:
                        f.write(line)
                    f.flush()  # Buffer'ı zorla temizle
                    os.fsync(f.fileno())  # Disk'e yazmayı zorla
                
                self.result_text.insert(tk.END, f"✅ Dosya yazıldı: {output_path}\n")
                self.root.update()
                    
            except Exception as e:
                self.result_text.insert(tk.END, f"❌ Dosya yazma hatası: {e}\n")
                raise
            self.root.update()
            
            # Dosyanın başarıyla oluşturulduğunu kontrol et
            if not output_path.exists():
                self.result_text.insert(tk.END, f"❌ Dosya bulunamadı: {output_path}\n")
                raise RuntimeError("Dosya oluşturulamadı!")
            
            # Dosya boyutunu kontrol et
            file_size = output_path.stat().st_size
            self.result_text.insert(tk.END, f"📊 Dosya boyutu: {file_size} byte\n")
            if file_size == 0:
                self.result_text.insert(tk.END, f"❌ Dosya boş!\n")
                raise RuntimeError("Oluşturulan dosya boş!")
            
            # Dosya içeriğini kontrol et
            try:
                with open(output_path, "r", encoding="utf-8") as f:
                    content = f.read()
                self.result_text.insert(tk.END, f"📄 Dosya içeriği okundu: {len(content)} karakter\n")
                if len(content) == 0:
                    self.result_text.insert(tk.END, f"❌ Dosya içeriği boş!\n")
                    raise RuntimeError("Dosya içeriği boş!")
            except Exception as e:
                self.result_text.insert(tk.END, f"❌ Dosya okuma hatası: {e}\n")
                raise
            
            self.result_text.insert(tk.END, f"✅ Dosya başarıyla oluşturuldu!\n")
            self.root.update()
            
            # Sonuçları göster
            result = f"""✅ İşlem başarıyla tamamlandı!

📁 Giriş Dosyası: {input_path.name}
📁 Çıkış Dosyası: {output_path.name}
📍 İşlenen Waypoint Sayısı: {waypoint_count}
📊 Dosya Boyutu: {file_size} byte

🛫 Orijinal Kalkış Koordinatları:
   Enlem: {takeoff_lat:.8f}
   Boylam: {takeoff_lon:.8f}

🎯 Yeni Kalkış Koordinatları:
   Enlem: {new_lat:.8f}
   Boylam: {new_lon:.8f}

📐 Kaydırma Miktarı:
   Enlem: {delta_lat:+.8f}
   Boylam: {delta_lon:+.8f}

💾 Dosya başarıyla kaydedildi: {output_path}
✅ Dosya varlığı doğrulandı!"""
            
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, result)
            
            # Başarı mesajı
            success_msg = f"""✅ Waypoint'ler başarıyla taşındı!

📊 İşlenen Waypoint Sayısı: {waypoint_count}
📁 Dosya: {output_path.name}
📊 Boyut: {file_size} byte
📍 Konum: {output_path.parent}

Dosya başarıyla oluşturuldu ve kaydedildi!"""
            
            messagebox.showinfo("✅ Başarılı", success_msg)
            
            # Durum göstergesini güncelle
            self.status_label.config(text="✅ Tamamlandı", foreground="green")
            
        except Exception as e:
            error_msg = f"❌ Hata oluştu: {str(e)}"
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, error_msg)
            
            # Durum göstergesini güncelle
            self.status_label.config(text="❌ Hata", foreground="red")
            
            messagebox.showerror("❌ Hata", f"İşlem sırasında hata oluştu:\n{str(e)}")
            
        finally:
            # Butonu tekrar aktif et
            self.process_button.config(state="normal")
    

def main():
    root = tk.Tk()
    app = WaypointTasiyiciGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
