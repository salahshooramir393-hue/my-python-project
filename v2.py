import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

class ImageAnalyzer:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Analyzer V2 - Display Images")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f0f0')
        
        self.image_paths = [None] * 4
        self.image_labels = []
        
        # عنوان
        title = tk.Label(root, text="Image Analyzer V2", font=("Arial", 18, "bold"),
                        bg='#f0f0f0', fg='#333333')
        title.pack(pady=10)
        
        # دکمه بارگذاری
        self.load_btn = tk.Button(root, text="Load 4 Images", command=self.load_images,
                                  bg='#4CAF50', fg='white', font=("Arial", 12, "bold"),
                                  padx=20, pady=10)
        self.load_btn.pack(pady=10)
        
        # فریم برای نمایش تصاویر
        self.images_frame = tk.Frame(root, bg='#f0f0f0')
        self.images_frame.pack(expand=True, fill='both', padx=20, pady=10)
        
        # ساخت ۴ فریم برای ۴ تصویر
        for i in range(4):
            # فریم هر تصویر
            frame = tk.Frame(self.images_frame, bg='white', relief='solid', bd=2)
            frame.grid(row=i//2, column=i%2, padx=10, pady=10, sticky='nsew')
            
            # عنوان تصویر
            label_title = tk.Label(frame, text=f"Image {i+1}", bg='white',
                                  font=("Arial", 10, "bold"))
            label_title.pack(pady=5)
            
            # برچسب برای نمایش تصویر
            image_label = tk.Label(frame, bg='white', width=250, height=200)
            image_label.pack(padx=10, pady=5)
            self.image_labels.append(image_label)
            
            # تنظیم وزن سطرها و ستون‌ها
            self.images_frame.grid_rowconfigure(i//2, weight=1)
            self.images_frame.grid_columnconfigure(i%2, weight=1)
        
        # اطلاعات دانشجو
        info = tk.Label(root, text="Amirhossein - 4021120110", font=("Arial", 10),
                       bg='#f0f0f0', fg='#666666')
        info.pack(side="bottom", pady=10)
    
    def load_images(self):
        # انتخاب ۴ تصویر
        paths = filedialog.askopenfilenames(
            title="Select 4 Images",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.gif")]
        )
        
        # بررسی تعداد تصاویر
        if len(paths) != 4:
            messagebox.showerror("Error", "Please select exactly 4 images!")
            return
        
        self.image_paths = list(paths)
        
        # نمایش تصاویر
        for i, path in enumerate(paths):
            try:
                # باز کردن و تغییر اندازه تصویر
                img = Image.open(path)
                img = img.resize((250, 200), Image.Resampling.LANCZOS)
                
                # تبدیل به PhotoImage
                photo = ImageTk.PhotoImage(img)
                
                # نمایش در برچسب
                self.image_labels[i].config(image=photo, text="")
                self.image_labels[i].image = photo  # نگه داشتن مرجع
                
            except Exception as e:
                self.image_labels[i].config(text=f"Error loading\n{os.path.basename(path)}")
        
        messagebox.showinfo("Success", "4 images loaded successfully!")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageAnalyzer(root)
    root.mainloop()