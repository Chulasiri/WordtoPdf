import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import sys
import subprocess
from pathlib import Path

class WordToPDFConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Word to PDF Converter")
        self.root.geometry("700x500")
        self.root.resizable(False, False)
        self.center_window()
        
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.configure_styles()
        self.create_ui()
        
        self.selected_files = []
        
    def center_window(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def configure_styles(self):
        self.style.configure('Title.TLabel', font=('Segoe UI', 24, 'bold'), foreground='#2C3E50')
        self.style.configure('Subtitle.TLabel', font=('Segoe UI', 10), foreground='#7F8C8D')
        self.style.configure('Custom.TFrame', background='#ECF0F1')
        self.style.configure('CustomButton.TButton', font=('Segoe UI', 11), padding=10)
        self.style.configure('ConvertButton.TButton', font=('Segoe UI', 12, 'bold'), padding=12)
        
    def create_ui(self):
        main_frame = tk.Frame(self.root, bg='#ECF0F1')
        main_frame.pack(fill='both', expand=True)
        
        header_frame = tk.Frame(main_frame, bg='#3498DB', height=100)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="Word to PDF", font=('Segoe UI', 28, 'bold'), 
                               bg='#3498DB', fg='white')
        title_label.pack(pady=(20, 5))
        
        subtitle_label = tk.Label(header_frame, text="แปลงไฟล์ Word เป็น PDF อย่างง่ายดาย", 
                                  font=('Segoe UI', 11), bg='#3498DB', fg='#E8F4FD')
        subtitle_label.pack()
        
        content_frame = tk.Frame(main_frame, bg='#ECF0F1')
        content_frame.pack(fill='both', expand=True, padx=40, pady=30)
        
        drop_frame = tk.Frame(content_frame, bg='white', bd=3, relief='groove')
        drop_frame.pack(fill='both', expand=True, pady=(0, 20))
        
        self.drop_label = tk.Label(drop_frame, text="📁 คลิกเลือกไฟล์ Word\nหรือลากไฟล์มาวางที่นี่", 
                                   font=('Segoe UI', 14), bg='white', fg='#7F8C8D',
                                   justify='center')
        self.drop_label.pack(expand=True, pady=40)
        
        button_frame = tk.Frame(content_frame, bg='#ECF0F1')
        button_frame.pack(fill='x')
        
        self.browse_btn = tk.Button(button_frame, text="📂 เลือกไฟล์", 
                                     font=('Segoe UI', 11), bg='#3498DB', fg='white',
                                     relief='flat', padx=25, pady=10, cursor='hand2',
                                     command=self.browse_files)
        self.browse_btn.pack(side='left', padx=(0, 10))
        
        self.clear_btn = tk.Button(button_frame, text="🗑️ ล้างรายการ", 
                                    font=('Segoe UI', 11), bg='#E74C3C', fg='white',
                                    relief='flat', padx=25, pady=10, cursor='hand2',
                                    command=self.clear_files)
        self.clear_btn.pack(side='left')
        
        self.convert_btn = tk.Button(button_frame, text="🔄 แปลงเป็น PDF", 
                                      font=('Segoe UI', 12, 'bold'), bg='#27AE60', fg='white',
                                      relief='flat', padx=30, pady=10, cursor='hand2',
                                      command=self.convert_to_pdf)
        self.convert_btn.pack(side='right')
        
        self.file_list_frame = tk.Frame(content_frame, bg='white', bd=1, relief='solid')
        self.file_list_frame.pack(fill='both', expand=True, pady=(10, 0))
        
        scrollbar = ttk.Scrollbar(self.file_list_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.file_listbox = tk.Listbox(self.file_list_frame, font=('Segoe UI', 10),
                                        bg='white', fg='#2C3E50', relief='flat',
                                        yscrollcommand=scrollbar.set, height=6)
        self.file_listbox.pack(fill='both', expand=True, padx=5, pady=5)
        scrollbar.config(command=self.file_listbox.yview)
        
        self.status_label = tk.Label(content_frame, text="ยังไม่ได้เลือกไฟล์", 
                                      font=('Segoe UI', 9), bg='#ECF0F1', fg='#95A5A6')
        self.status_label.pack(pady=(10, 0))
        
        self.progress = ttk.Progressbar(content_frame, mode='determinate', length=300)
        
        self.drop_frame_bindings(drop_frame)
        
    def drop_frame_bindings(self, frame):
        frame.bind('<Button-1>', lambda e: self.browse_files())
        frame.bind('<Enter>', lambda e: self.on_enter_drop(e))
        frame.bind('<Leave>', lambda e: self.on_leave_drop(e))
        
    def on_enter_drop(self, event):
        self.drop_label.config(bg='#F8F9FA', fg='#3498DB')
        
    def on_leave_drop(self, event):
        self.drop_label.config(bg='white', fg='#7F8C8D')
        
    def browse_files(self):
        files = filedialog.askopenfilenames(
            title="เลือกไฟล์ Word",
            filetypes=[("Word Files", "*.docx *.doc"), ("All Files", "*.*")]
        )
        if files:
            for f in files:
                if f not in self.selected_files:
                    self.selected_files.append(f)
            self.update_file_list()
            
    def clear_files(self):
        self.selected_files = []
        self.update_file_list()
        
    def update_file_list(self):
        self.file_listbox.delete(0, 'end')
        for i, f in enumerate(self.selected_files, 1):
            filename = os.path.basename(f)
            self.file_listbox.insert('end', f"{i}. {filename}")
        count = len(self.selected_files)
        self.status_label.config(
            text=f"เลือกแล้ว {count} ไฟล์" if count > 0 else "ยังไม่ได้เลือกไฟล์",
            fg='#27AE60' if count > 0 else '#95A5A6'
        )
        
    def convert_to_pdf(self):
        if not self.selected_files:
            messagebox.showwarning("แจ้งเตือน", "กรุณาเลือกไฟล์ Word อย่างน้อย 1 ไฟล์")
            return
            
        output_dir = filedialog.askdirectory(title="เลือกโฟลเดอร์สำหรับบันทึก PDF")
        if not output_dir:
            return
            
        self.progress.pack(pady=10)
        self.convert_btn.config(state='disabled', text="⏳ กำลังแปลง...")
        
        success_count = 0
        fail_count = 0
        
        for i, word_file in enumerate(self.selected_files):
            try:
                self.root.update_idletasks()
                self.progress['value'] = ((i + 1) / len(self.selected_files)) * 100
                
                success = self.word_to_pdf(word_file, output_dir)
                if success:
                    success_count += 1
                else:
                    fail_count += 1
                    
            except Exception as e:
                fail_count += 1
                print(f"Error converting {word_file}: {e}")
                
        self.progress.pack_forget()
        self.convert_btn.config(state='normal', text="🔄 แปลงเป็น PDF")
        
        if fail_count == 0:
            messagebox.showinfo("สำเร็จ", f"แปลงไฟล์สำเร็จ {success_count} ไฟล์\nบันทึกที่: {output_dir}")
        else:
            messagebox.showwarning("เสร็จบางส่วน", f"สำเร็จ: {success_count} ไฟล์\nล้มเหลว: {fail_count} ไฟล์\nบันทึกที่: {output_dir}")
            
    def word_to_pdf(self, word_path, output_dir):
        try:
            from docx2pdf import convert
            output_name = Path(word_path).stem + '.pdf'
            output_path = os.path.join(output_dir, output_name)
            convert(word_path, output_path)
            return True
        except ImportError:
            return self.word_to_pdf_with_win32(word_path, output_dir)
        except Exception as e:
            print(f"docx2pdf failed: {e}")
            return self.word_to_pdf_with_win32(word_path, output_dir)
            
    def word_to_pdf_with_win32(self, word_path, output_dir):
        try:
            import win32com.client
            import pythoncom
            
            pythoncom.CoInitialize()
            
            word = win32com.client.Dispatch("Word.Application")
            word.Visible = False
            
            doc = word.Documents.Open(os.path.abspath(word_path))
            output_name = Path(word_path).stem + '.pdf'
            output_path = os.path.join(output_dir, output_name)
            
            doc.SaveAs(os.path.abspath(output_path), FileFormat=17)
            doc.Close()
            word.Quit()
            
            pythoncom.CoUninitialize()
            return True
            
        except Exception as e:
            print(f"win32com failed: {e}")
            messagebox.showerror("ข้อผิดพลาด", f"ไม่สามารถแปลงไฟล์ได้\n{word_path}")
            return False

def main():
    root = tk.Tk()
    app = WordToPDFConverter(root)
    root.mainloop()

if __name__ == "__main__":
    main()
