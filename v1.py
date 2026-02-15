import tkinter as tk
from tkinter import filedialog, messagebox

class ImageAnalyzer:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Analyzer V1 - Simple Version")
        self.root.geometry("400x300")
        
        self.image_paths = []
        
        # عنوان
        title = tk.Label(root, text="Image Analyzer V1", font=("Arial", 16, "bold"))
        title.pack(pady=20)
        
        # دکمه بارگذاری
        self.load_btn = tk.Button(root, text="Load Images", command=self.load_images,
                                  bg="blue", fg="white", font=("Arial", 12))
        self.load_btn.pack(pady=20)
        
        # برچسب نمایش نتیجه
        self.result_label = tk.Label(root, text="No images loaded", font=("Arial", 10))
        self.result_label.pack(pady=10)
        
        # اطلاعات دانشجو
        info = tk.Label(root, text="Amirhossein - 4021120110", font=("Arial", 8))
        info.pack(side="bottom", pady=10)
    
    def load_images(self):
        # انتخاب فایل
        paths = filedialog.askopenfilenames(
            title="Select Images",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
        )
        
        if paths:
            self.image_paths = list(paths)
            self.result_label.config(text=f"Loaded: {len(paths)} images")
            messagebox.showinfo("Success", f"{len(paths)} images loaded successfully!")
        else:
            messagebox.showwarning("Warning", "No images selected!")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageAnalyzer(root)
    root.mainloop()