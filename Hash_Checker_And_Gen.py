import customtkinter as ctk
from tkinter import filedialog
import hashlib
import requests
import threading
import os

# Cấu hình giao diện mặc định
ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class HashVerifyApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("HashVerify Pro - Data Integrity Checker")
        self.geometry("650x600")
        self.resizable(False, False)

        # Tiêu đề
        self.title_label = ctk.CTkLabel(self, text="HashVerify Pro", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.pack(pady=(20, 10))

        # Tabs cho File và Link
        self.tabview = ctk.CTkTabview(self, width=600, height=150)
        self.tabview.pack(padx=20, pady=10)
        
        self.tabview.add("Check File")
        self.tabview.add("Check Link")

        # --- TAB: FILE ---
        self.file_path_var = ctk.StringVar()
        self.file_entry = ctk.CTkEntry(self.tabview.tab("Check File"), textvariable=self.file_path_var, width=420, placeholder_text="Chọn file cần check...")
        self.file_entry.grid(row=0, column=0, padx=10, pady=20)
        
        self.browse_btn = ctk.CTkButton(self.tabview.tab("Check File"), text="Duyệt File", width=100, command=self.browse_file)
        self.browse_btn.grid(row=0, column=1, padx=10, pady=20)

        # --- TAB: LINK ---
        self.url_var = ctk.StringVar()
        self.url_entry = ctk.CTkEntry(self.tabview.tab("Check Link"), textvariable=self.url_var, width=540, placeholder_text="Nhập URL trực tiếp của file...")
        self.url_entry.pack(padx=10, pady=20)

        # --- PHẦN CẤU HÌNH CHECK ---
        self.config_frame = ctk.CTkFrame(self, width=600)
        self.config_frame.pack(padx=20, pady=10, fill="x")

        # Chọn loại Hash
        self.hash_type_label = ctk.CTkLabel(self.config_frame, text="Thuật toán:")
        self.hash_type_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        self.hash_type_var = ctk.StringVar(value="MD5")
        self.hash_dropdown = ctk.CTkComboBox(self.config_frame, values=["MD5", "SHA-256"], variable=self.hash_type_var, width=120)
        self.hash_dropdown.grid(row=0, column=1, padx=10, pady=10, sticky="w")

        # Nhập mã hash cho sẵn (Optional)
        self.expected_hash_var = ctk.StringVar()
        self.expected_hash_entry = ctk.CTkEntry(self.config_frame, textvariable=self.expected_hash_var, width=350, placeholder_text="Nhập mã Hash có sẵn để so sánh (Không bắt buộc)")
        self.expected_hash_entry.grid(row=0, column=2, padx=10, pady=10)

        # Nút thực thi
        self.action_btn = ctk.CTkButton(self, text="Tiến hành kiểm tra", font=ctk.CTkFont(size=16, weight="bold"), height=40, command=self.start_processing)
        self.action_btn.pack(pady=15)

        # --- KẾT QUẢ ---
        self.result_frame = ctk.CTkFrame(self, width=600)
        self.result_frame.pack(padx=20, pady=10, fill="both", expand=True)

        self.status_label = ctk.CTkLabel(self.result_frame, text="Trạng thái: Đang chờ...", font=ctk.CTkFont(size=14))
        self.status_label.pack(pady=10)

        self.generated_hash_entry = ctk.CTkEntry(self.result_frame, width=550, state="readonly", justify="center")
        self.generated_hash_entry.pack(pady=10)

        self.match_label = ctk.CTkLabel(self.result_frame, text="", font=ctk.CTkFont(size=18, weight="bold"))
        self.match_label.pack(pady=10)

    def browse_file(self):
        filename = filedialog.askopenfilename()
        if filename:
            self.file_path_var.set(filename)

    def set_ui_state(self, state):
        self.action_btn.configure(state=state)
        self.browse_btn.configure(state=state)

    def start_processing(self):
        current_tab = self.tabview.get()
        target = self.file_path_var.get() if current_tab == "Check File" else self.url_var.get()
        
        if not target:
            self.status_label.configure(text="Lỗi: Vui lòng chọn File hoặc nhập URL!", text_color="red")
            return

        self.set_ui_state("disabled")
        self.status_label.configure(text="Đang xử lý, vui lòng đợi...", text_color="orange")
        self.match_label.configure(text="")
        
        # Chạy luồng riêng để UI không bị đơ
        threading.Thread(target=self.process_hash, args=(current_tab, target), daemon=True).start()

    def process_hash(self, mode, target):
        hash_algo = hashlib.md5() if self.hash_type_var.get() == "MD5" else hashlib.sha256()
        generated_hash = ""

        try:
            if mode == "Check File":
                if not os.path.exists(target):
                    raise FileNotFoundError("Không tìm thấy file.")
                with open(target, "rb") as f:
                    for chunk in iter(lambda: f.read(4096), b""):
                        hash_algo.update(chunk)
                generated_hash = hash_algo.hexdigest()

            elif mode == "Check Link":
                response = requests.get(target, stream=True, timeout=10)
                response.raise_for_status()
                for chunk in response.iter_content(chunk_size=4096):
                    if chunk:
                        hash_algo.update(chunk)
                generated_hash = hash_algo.hexdigest()

            # Cập nhật UI an toàn từ luồng phụ
            self.after(0, self.update_results, generated_hash, True)

        except Exception as e:
            self.after(0, self.update_results, str(e), False)

    def update_results(self, result_text, success):
        self.set_ui_state("normal")
        
        self.generated_hash_entry.configure(state="normal")
        self.generated_hash_entry.delete(0, "end")
        
        if success:
            self.status_label.configure(text="Hoàn thành!", text_color="green")
            self.generated_hash_entry.insert(0, result_text)
            
            expected = self.expected_hash_var.get().strip().lower()
            if expected:
                if expected == result_text.lower():
                    self.match_label.configure(text="✅ KHỚP NHAU (MATCHED)", text_color="green")
                else:
                    self.match_label.configure(text="❌ KHÔNG KHỚP (MISMATCH)", text_color="red")
            else:
                self.match_label.configure(text="Đã tạo mã Hash thành công.", text_color="gray")
        else:
            self.status_label.configure(text="Lỗi trong quá trình xử lý!", text_color="red")
            self.generated_hash_entry.insert(0, result_text)
            self.match_label.configure(text="")
            
        self.generated_hash_entry.configure(state="readonly")

if __name__ == "__main__":
    app = HashVerifyApp()
    app.mainloop()
