import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import numpy as np
from PIL import Image, ImageTk, ImageFilter, ImageOps
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import os
import tempfile

class ImageAnalyzer:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Analyzer V3 - Final Version")
        self.root.geometry("1000x800")
        self.root.configure(bg='#2c3e50')
        
        self.image_paths = [None] * 4
        self.results = []
        
        # استایل
        style = ttk.Style()
        style.theme_use("clam")
        style.configure('TButton', font=('Arial', 10, 'bold'))
        style.configure('TLabel', font=('Arial', 10), background='#2c3e50', foreground='white')
        style.configure('TLabelframe', background='#34495e', foreground='white')
        style.configure('TLabelframe.Label', background='#34495e', foreground='white', font=('Arial', 11, 'bold'))
        
        # عنوان
        title = tk.Label(root, text="Image Analyzer V3 - Final Version", 
                        font=("Arial", 20, "bold"), bg='#2c3e50', fg='white')
        title.pack(pady=10)
        
        # فریم بالایی برای دکمه‌ها
        top_frame = ttk.Frame(root)
        top_frame.pack(pady=20)
        
        # دکمه‌ها
        self.load_btn = ttk.Button(top_frame, text="📁 Load 4 Images", command=self.load_images)
        self.load_btn.pack(side=tk.LEFT, padx=5)
        
        self.run_btn = ttk.Button(top_frame, text="🔍 Analyze Images", command=self.process, state=tk.DISABLED)
        self.run_btn.pack(side=tk.LEFT, padx=5)
        
        self.pdf_btn = ttk.Button(top_frame, text="📄 Export PDF", command=self.export_pdf, state=tk.DISABLED)
        self.pdf_btn.pack(side=tk.LEFT, padx=5)
        
        # فریم اصلی برای تصاویر
        main_frame = ttk.Frame(root)
        main_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
        
        self.img_labels = []
        self.txt_labels = []
        
        # ساخت ۴ فریم برای ۴ تصویر
        for i in range(4):
            # فریم هر تصویر
            frame = ttk.LabelFrame(main_frame, text=f"Image {i+1}")
            frame.grid(row=i // 2, column=i % 2, padx=10, pady=10, sticky="nsew")
            
            # برچسب تصویر
            img_label = ttk.Label(frame)
            img_label.pack(pady=10)
            self.img_labels.append(img_label)
            
            # برچسب اطلاعات
            txt_label = ttk.Label(frame, text="No image loaded")
            txt_label.pack(pady=5)
            self.txt_labels.append(txt_label)
            
            # تنظیم وزن سطرها و ستون‌ها
            main_frame.grid_rowconfigure(i // 2, weight=1)
            main_frame.grid_columnconfigure(i % 2, weight=1)
        
        # اطلاعات دانشجو
        info = tk.Label(root, text="Amirhossein - 4021120110", font=("Arial", 10),
                       bg='#2c3e50', fg='#95a5a6')
        info.pack(side="bottom", pady=10)
    
    def load_images(self):
        paths = filedialog.askopenfilenames(
            title="Select 4 Images",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.gif")]
        )
        
        if len(paths) != 4:
            messagebox.showerror("Error", "Please select exactly 4 images!")
            return
        
        self.image_paths = list(paths)
        
        for i, path in enumerate(paths):
            try:
                # باز کردن و تغییر اندازه تصویر
                img = Image.open(path).convert("RGB")
                img.thumbnail((250, 200))
                
                # نمایش تصویر
                tk_img = ImageTk.PhotoImage(img)
                self.img_labels[i].config(image=tk_img)
                self.img_labels[i].image = tk_img
                
                # نمایش اطلاعات
                filename = os.path.basename(path)
                w, h = img.size
                self.txt_labels[i].config(
                    text=f"{filename}\nSize: {w} x {h}"
                )
                
            except Exception as e:
                self.txt_labels[i].config(text=f"Error loading {os.path.basename(path)}")
        
        self.run_btn.config(state=tk.NORMAL)
        messagebox.showinfo("Success", "4 images loaded successfully!")
    
    def process(self):
        self.results.clear()
        
        effects = ["Grayscale", "Horizontal Flip", "Saturation Boost", "Blur Effect"]
        
        for i, path in enumerate(self.image_paths):
            try:
                # باز کردن تصویر
                img = Image.open(path).convert("RGB")
                
                # اعمال افکت‌های مختلف
                if i == 0:
                    # Grayscale
                    out = img.convert("L").convert("RGB")
                    
                elif i == 1:
                    # Horizontal Flip
                    out = ImageOps.mirror(img)
                    
                elif i == 2:
                    # Saturation Boost
                    out = img.convert("HSV")
                    h, s, v = out.split()
                    s = s.point(lambda x: min(255, int(x * 1.5)))
                    out = Image.merge("HSV", (h, s, v)).convert("RGB")
                    
                else:
                    # Blur Effect
                    out = img.filter(ImageFilter.GaussianBlur(radius=2))
                
                # ذخیره نتیجه
                self.results.append((out, effects[i]))
                
                # نمایش تصویر نتیجه
                display_img = out.copy()
                display_img.thumbnail((250, 200))
                tk_img = ImageTk.PhotoImage(display_img)
                self.img_labels[i].config(image=tk_img)
                self.img_labels[i].image = tk_img
                
                # محاسبه میانگین روشنایی
                img_array = np.array(out)
                mean_val = float(np.mean(img_array))
                
                # نمایش اطلاعات
                self.txt_labels[i].config(
                    text=f"{effects[i]}\nMean: {mean_val:.2f}"
                )
                
            except Exception as e:
                self.txt_labels[i].config(text=f"Error processing image {i+1}")
        
        self.pdf_btn.config(state=tk.NORMAL)
        messagebox.showinfo("Processing Complete", "All images processed successfully!")
    
    def export_pdf(self):
        if not self.results:
            messagebox.showwarning("No Results", "Please analyze images first!")
            return
        
        # انتخاب محل ذخیره PDF
        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            title="Save PDF Report"
        )
        
        if not file_path:
            return
        
        try:
            # ایجاد PDF
            c = canvas.Canvas(file_path, pagesize=letter)
            width, height = letter
            
            # عنوان
            c.setFont("Helvetica-Bold", 20)
            c.drawCentredString(width / 2, height - 50, "Image Analysis Report")
            
            # اطلاعات دانشجو
            c.setFont("Helvetica", 12)
            c.drawCentredString(width / 2, height - 80, "Amirhossein - 4021120110")
            
            y_position = height - 150
            
            # اضافه کردن تصاویر و نتایج
            for i, (img, effect_name) in enumerate(self.results):
                if y_position < 300:
                    c.showPage()
                    y_position = height - 80
                
                # ذخیره موقت تصویر
                with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
                    img.save(tmp.name, format='PNG')
                    temp_path = tmp.name
                
                # عنوان افکت
                c.setFont("Helvetica-Bold", 14)
                c.drawString(50, y_position, f"Image {i+1}: {effect_name}")
                
                # تصویر
                c.drawImage(temp_path, 50, y_position - 150, width=200, height=150)
                
                # اطلاعات اضافی
                img_array = np.array(img)
                mean_val = np.mean(img_array)
                c.setFont("Helvetica", 10)
                c.drawString(300, y_position - 50, f"Effect: {effect_name}")
                c.drawString(300, y_position - 70, f"Mean Brightness: {mean_val:.2f}")
                
                # پاک کردن فایل موقت
                os.remove(temp_path)
                
                y_position -= 220
            
            # ذخیره PDF
            c.save()
            messagebox.showinfo("Success", f"PDF report saved successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create PDF: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageAnalyzer(root)
    root.mainloop()