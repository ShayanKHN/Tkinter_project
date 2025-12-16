import tkinter as tk
from tkinter import messagebox, ttk
import random
import time
import threading

class TypingSpeedTest:
    def __init__(self, root):
        self.root = root
        self.root.title("مسابقه سرعت تایپ")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f0f0')
        
        # پارامترهای بازی
        self.max_time = 15  # حداکثر زمان برای هر دور (ثانیه)
        self.rounds = 5     # تعداد دورهای بازی
        self.num_players = 3  # تعداد بازیکنان
        self.wait_time = 3   # زمان انتظار بین بازیکنان (ثانیه)
        
        # داده‌های بازیکنان
        self.players = []
        self.player_names = []  # نام‌های وارد شده توسط کاربر
        
        # وضعیت بازی
        self.current_round = 0
        self.current_player = 0
        self.current_letter = ''
        self.start_time = 0
        self.timer_running = False
        self.wait_timer_running = False
        self.timer_thread = None
        self.wait_timer_thread = None
        self.time_left = self.max_time
        self.wait_time_left = self.wait_time
        self.game_started = False
        
        # رابط کاربری
        self.setup_ui()
        
    def setup_ui(self):
        # عنوان برنامه
        title_label = tk.Label(
            self.root,
            text="مسابقه سرعت تایپ حروف انگلیسی",
            font=('Tahoma', 18, 'bold'),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        title_label.pack(pady=20)
        
        # فریم دریافت نام بازیکنان (فقط قبل از شروع بازی)
        self.name_frame = tk.Frame(self.root, bg='#f0f0f0')
        self.name_frame.pack(pady=10)
        
        tk.Label(
            self.name_frame,
            text="نام بازیکنان را وارد کنید:",
            font=('Tahoma', 14),
            bg='#f0f0f0',
            fg='#34495e'
        ).pack(pady=5)
        
        self.name_entries = []
        for i in range(self.num_players):
            frame = tk.Frame(self.name_frame, bg='#f0f0f0')
            frame.pack(pady=5)
            
            tk.Label(
                frame,
                text=f"بازیکن {i+1}:",
                font=('Tahoma', 12),
                bg='#f0f0f0',
                fg='#34495e',
                width=10
            ).pack(side=tk.LEFT)
            
            entry = tk.Entry(
                frame,
                font=('Tahoma', 12),
                width=20
            )
            entry.pack(side=tk.LEFT)
            if i == 0:
                entry.insert(0, "بازیکن 1")
            elif i == 1:
                entry.insert(0, "بازیکن 2")
            else:
                entry.insert(0, "بازیکن 3")
            self.name_entries.append(entry)
        
        # فریم نمایش اطلاعات
        self.info_frame = tk.Frame(self.root, bg='#f0f0f0')
        self.info_frame.pack(pady=10)
        
        # برچسب اطلاعات دور و بازیکن
        self.round_label = tk.Label(
            self.info_frame,
            text="دور: 1/5",
            font=('Tahoma', 14),
            bg='#f0f0f0',
            fg='#34495e'
        )
        self.round_label.pack(side=tk.LEFT, padx=20)
        
        self.player_label = tk.Label(
            self.info_frame,
            text="بازیکن: -",
            font=('Tahoma', 14),
            bg='#f0f0f0',
            fg='#34495e'
        )
        self.player_label.pack(side=tk.LEFT, padx=20)
        
        # نمایش زمان انتظار بین بازیکنان
        self.wait_label = tk.Label(
            self.info_frame,
            text="",
            font=('Tahoma', 14, 'bold'),
            bg='#f0f0f0',
            fg='#9b59b6'
        )
        self.wait_label.pack(side=tk.LEFT, padx=20)
        
        # نمایش زمان
        self.timer_label = tk.Label(
            self.root,
            text="زمان باقی‌مانده: 15 ثانیه",
            font=('Tahoma', 16, 'bold'),
            bg='#f0f0f0',
            fg='#e74c3c'
        )
        self.timer_label.pack(pady=10)
        
        # نمایش حرف تصادفی
        self.letter_frame = tk.Frame(self.root, bg='#ecf0f1', height=180, width=180)
        self.letter_frame.pack(pady=20)
        self.letter_frame.pack_propagate(False)
        
        self.letter_label = tk.Label(
            self.letter_frame,
            text="",
            font=('Arial', 70, 'bold'),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        self.letter_label.place(relx=0.5, rely=0.5, anchor='center')
        
        # فریم نمایش تیک/ضربدر
        self.result_frame = tk.Frame(self.root, bg='#f0f0f0')
        self.result_frame.pack(pady=5)
        
        self.result_label = tk.Label(
            self.result_frame,
            text="",
            font=('Arial', 40),
            bg='#f0f0f0',
            fg='#27ae60'
        )
        self.result_label.pack()
        
        # ورودی کاربر
        self.input_frame = tk.Frame(self.root, bg='#f0f0f0')
        self.input_frame.pack(pady=15)
        
        tk.Label(
            self.input_frame,
            text="حرف نمایش داده شده را تایپ کنید:",
            font=('Tahoma', 12),
            bg='#f0f0f0',
            fg='#34495e'
        ).pack(side=tk.LEFT, padx=10)
        
        self.entry = tk.Entry(
            self.input_frame,
            font=('Arial', 18),
            width=8,
            justify='center'
        )
        self.entry.pack(side=tk.LEFT, padx=10)
        self.entry.bind('<Return>', self.check_input)
        
        # دکمه شروع
        self.start_button = tk.Button(
            self.root,
            text="شروع مسابقه",
            font=('Tahoma', 14),
            bg='#27ae60',
            fg='white',
            padx=25,
            pady=10,
            command=self.start_game
        )
        self.start_button.pack(pady=15)
        
        # دکمه بازنشانی
        reset_button = tk.Button(
            self.root,
            text="بازنشانی بازی",
            font=('Tahoma', 12),
            bg='#e74c3c',
            fg='white',
            padx=20,
            pady=6,
            command=self.reset_game
        )
        reset_button.pack(pady=10)
        
        # نمایش امتیازات
        self.scores_frame = tk.Frame(self.root, bg='#f0f0f0')
        self.scores_frame.pack(pady=20, fill=tk.X, padx=50)
        
        # ایجاد جدول امتیازات
        columns = ('نام', 'امتیاز', 'میانگین زمان', 'دقت', 'تعداد حروف')
        self.scores_tree = ttk.Treeview(self.scores_frame, columns=columns, show='headings', height=6)
        
        # تعریف ستون‌ها
        for col in columns:
            self.scores_tree.heading(col, text=col)
            self.scores_tree.column(col, width=140, anchor='center')
        
        self.scores_tree.pack(fill=tk.X)
        
        # نوار وضعیت
        self.status_label = tk.Label(
            self.root,
            text="نام بازیکنان را وارد کرده و دکمه 'شروع مسابقه' را کلیک کنید",
            font=('Tahoma', 11),
            bg='#f0f0f0',
            fg='#7f8c8d',
            relief=tk.SUNKEN,
            anchor=tk.W,
            padx=10
        )
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)
    
    def generate_random_letter(self):
        """ایجاد یک حرف تصادفی انگلیسی"""
        letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        return random.choice(letters)
    
    def start_game(self):
        """شروع بازی"""
        # دریافت نام بازیکنان
        self.player_names = []
        for i in range(self.num_players):
            name = self.name_entries[i].get().strip()
            if not name:
                name = f"بازیکن {i+1}"
            self.player_names.append(name)
        
        # ایجاد داده‌های بازیکنان با نام‌های وارد شده
        self.players = []
        for i in range(self.num_players):
            self.players.append({
                'name': self.player_names[i],
                'score': 0,
                'total_time': 0,
                'correct_letters': 0,
                'total_letters': 0,
                'history': []
            })
        
        # مخفی کردن فریم دریافت نام
        self.name_frame.pack_forget()
        
        # به‌روزرسانی وضعیت
        self.game_started = True
        self.start_button.config(state=tk.DISABLED)
        self.current_round = 1
        self.current_player = 0
        
        # شروع اولین دور با انتظار
        self.status_label.config(text="مسابقه شروع شد! آماده باشید...")
        self.update_display()
        self.start_wait_period()
    
    def start_wait_period(self):
        """شروع دوره انتظار بین بازیکنان"""
        self.wait_timer_running = True
        self.wait_time_left = self.wait_time
        
        # فعال کردن نمایش زمان انتظار
        self.wait_label.config(text=f"شروع به زودی: {self.wait_time_left}")
        
        # به‌روزرسانی وضعیت
        if self.current_player == 0 and self.current_round == 1:
            self.status_label.config(text="آماده باشید! مسابقه به زودی شروع می‌شود...")
        else:
            next_player = self.players[(self.current_player + 1) % self.num_players]['name']
            self.status_label.config(text=f"آماده باشید! نوبت {next_player} به زودی شروع می‌شود...")
        
        # شروع تایمر انتظار در یک نخ جداگانه
        self.wait_timer_thread = threading.Thread(target=self.run_wait_timer)
        self.wait_timer_thread.start()
    
    def run_wait_timer(self):
        """اجرای تایمر انتظار"""
        while self.wait_time_left > 0 and self.wait_timer_running:
            time.sleep(1)
            self.wait_time_left -= 1
            
            # به‌روزرسانی نمایش زمان انتظار
            self.root.after(0, self.update_wait_display)
            
            if self.wait_time_left <= 0:
                self.root.after(0, self.wait_period_over)
                break
    
    def update_wait_display(self):
        """به‌روزرسانی نمایش زمان انتظار"""
        self.wait_label.config(text=f"شروع به زودی: {self.wait_time_left}")
        
        # تغییر رنگ بر اساس زمان باقی‌مانده
        if self.wait_time_left <= 1:
            self.wait_label.config(fg='#e74c3c')  # قرمز
        elif self.wait_time_left <= 2:
            self.wait_label.config(fg='#f39c12')  # نارنجی
        else:
            self.wait_label.config(fg='#3498db')  # آبی
    
    def wait_period_over(self):
        """پایان دوره انتظار"""
        self.wait_timer_running = False
        self.wait_label.config(text="")
        self.start_round()
    
    def start_round(self):
        """شروع یک دور جدید"""
        if self.current_round > self.rounds:
            self.end_game()
            return
            
        # به‌روزرسانی برچسب‌ها
        self.round_label.config(text=f"دور: {self.current_round}/{self.rounds}")
        self.player_label.config(text=f"بازیکن: {self.players[self.current_player]['name']}")
        
        # تولید حرف تصادفی
        self.current_letter = self.generate_random_letter()
        self.letter_label.config(text=self.current_letter)
        
        # پاک کردن ورودی و نتیجه قبلی
        self.entry.delete(0, tk.END)
        self.entry.focus_set()
        self.result_label.config(text="")
        
        # شروع تایمر اصلی
        self.time_left = self.max_time
        self.start_time = time.time()
        self.timer_running = True
        self.timer_thread = threading.Thread(target=self.run_timer)
        self.timer_thread.start()
        
        # به‌روزرسانی وضعیت
        self.status_label.config(text=f"{self.players[self.current_player]['name']}: حرف '{self.current_letter}' را تایپ کنید")
    
    def run_timer(self):
        """اجرای تایمر به صورت جداگانه"""
        while self.time_left > 0 and self.timer_running:
            time.sleep(0.1)
            elapsed = time.time() - self.start_time
            self.time_left = self.max_time - elapsed
            
            # به‌روزرسانی تایمر در رابط کاربری
            self.root.after(0, self.update_timer_display)
            
            if self.time_left <= 0:
                self.root.after(0, self.time_up)
                break
    
    def update_timer_display(self):
        """به‌روزرسانی نمایش تایمر"""
        self.timer_label.config(text=f"زمان باقی‌مانده: {self.time_left:.1f} ثانیه")
        
        # تغییر رنگ بر اساس زمان باقی‌مانده
        if self.time_left < 5:
            self.timer_label.config(fg='#e74c3c')  # قرمز
        elif self.time_left < 10:
            self.timer_label.config(fg='#f39c12')  # نارنجی
        else:
            self.timer_label.config(fg='#27ae60')  # سبز
    
    def time_up(self):
        """پایان زمان"""
        if not self.timer_running:
            return
            
        self.timer_running = False
        self.show_result("✕", "#e74c3c")  # نمایش ضربدر قرمز
        self.record_result(False)
        self.root.after(1000, self.next_turn)
    
    def check_input(self, event=None):
        """بررسی ورودی کاربر"""
        if not self.timer_running:
            return
            
        user_input = self.entry.get().strip().upper()
        
        if user_input == self.current_letter:
            # محاسبه زمان پاسخ
            response_time = time.time() - self.start_time
            self.show_result("✓", "#27ae60")  # نمایش تیک سبز
            self.record_result(True, response_time)
        else:
            self.show_result("✕", "#e74c3c")  # نمایش ضربدر قرمز
            self.record_result(False)
        
        self.timer_running = False
        self.root.after(1000, self.next_turn)
    
    def show_result(self, symbol, color):
        """نمایش تیک یا ضربدر"""
        self.result_label.config(text=symbol, fg=color)
    
    def record_result(self, correct, response_time=None):
        """ثبت نتیجه دور"""
        player = self.players[self.current_player]
        player['total_letters'] += 1
        
        if correct and response_time:
            player['correct_letters'] += 1
            player['total_time'] += response_time
            # امتیاز: هرچه سریع‌تر پاسخ دهد، امتیاز بیشتری می‌گیرد
            score = max(1, int((self.max_time - response_time) * 10))
            player['score'] += score
            
            player['history'].append({
                'round': self.current_round,
                'letter': self.current_letter,
                'correct': True,
                'time': response_time,
                'score': score
            })
            
            # نمایش بازخورد
            self.status_label.config(text=f"درست! زمان پاسخ: {response_time:.2f} ثانیه. امتیاز: +{score}")
        else:
            player['history'].append({
                'round': self.current_round,
                'letter': self.current_letter,
                'correct': False,
                'time': self.max_time if response_time is None else response_time,
                'score': 0
            })
            
            if response_time is None:
                self.status_label.config(text=f"زمان شما به پایان رسید!")
            else:
                self.status_label.config(text=f"نادرست! حرف صحیح: '{self.current_letter}' بود")
        
        # به‌روزرسانی جدول امتیازات
        self.update_scores_table()
    
    def next_turn(self):
        """انتقال نوبت به بازیکن بعدی"""
        # پاک کردن نمایش حرف و نتیجه
        self.letter_label.config(text="")
        self.result_label.config(text="")
        
        # اگر همه بازیکنان این دور را انجام دادند
        self.current_player += 1
        if self.current_player >= self.num_players:
            self.current_player = 0
            self.current_round += 1
        
        # اگر بازی تمام نشده، دوره انتظار را شروع کن
        if self.current_round <= self.rounds:
            self.start_wait_period()
        else:
            self.end_game()
    
    def update_scores_table(self):
        """به‌روزرسانی جدول امتیازات"""
        # پاک کردن ردیف‌های قبلی
        for row in self.scores_tree.get_children():
            self.scores_tree.delete(row)
        
        # افزودن داده‌های جدید
        for player in self.players:
            # محاسبه میانگین زمان پاسخ
            avg_time = 0
            if player['correct_letters'] > 0:
                avg_time = player['total_time'] / player['correct_letters']
            
            # محاسبه دقت
            accuracy = 0
            if player['total_letters'] > 0:
                accuracy = (player['correct_letters'] / player['total_letters']) * 100
            
            self.scores_tree.insert('', 'end', values=(
                player['name'],
                player['score'],
                f"{avg_time:.2f} ثانیه",
                f"{accuracy:.1f}%",
                f"{player['correct_letters']}/{player['total_letters']}"
            ))
    
    def update_display(self):
        """به‌روزرسانی نمایش"""
        self.update_scores_table()
    
    def end_game(self):
        """پایان بازی و نمایش نتایج نهایی"""
        self.timer_running = False
        self.wait_timer_running = False
        self.start_button.config(state=tk.NORMAL)
        
        # پیدا کردن برنده
        winner = max(self.players, key=lambda x: x['score'])
        
        # ایجاد متن نتایج
        result_text = "نتایج نهایی مسابقه:\n\n"
        for i, player in enumerate(self.players):
            accuracy = 0
            if player['total_letters'] > 0:
                accuracy = (player['correct_letters'] / player['total_letters']) * 100
            
            avg_time = 0
            if player['correct_letters'] > 0:
                avg_time = player['total_time'] / player['correct_letters']
            
            result_text += f"{player['name']}:\n"
            result_text += f"  امتیاز: {player['score']}\n"
            result_text += f"  دقت: {accuracy:.1f}%\n"
            result_text += f"  میانگین زمان پاسخ: {avg_time:.2f} ثانیه\n"
            result_text += f"  حروف صحیح: {player['correct_letters']} از {player['total_letters']}\n\n"
        
        result_text += f"🏆 برنده: {winner['name']} با امتیاز {winner['score']} 🏆"
        
        # نمایش نتایج در پنجره جداگانه
        result_window = tk.Toplevel(self.root)
        result_window.title("نتایج نهایی")
        result_window.geometry("500x450")
        result_window.configure(bg='#f0f0f0')
        
        tk.Label(
            result_window,
            text="نتایج نهایی مسابقه",
            font=('Tahoma', 16, 'bold'),
            bg='#f0f0f0',
            fg='#2c3e50'
        ).pack(pady=20)
        
        result_textbox = tk.Text(
            result_window,
            font=('Tahoma', 12),
            bg='white',
            fg='#2c3e50',
            height=18,
            width=50,
            wrap=tk.WORD
        )
        result_textbox.pack(pady=10, padx=20)
        result_textbox.insert(tk.END, result_text)
        result_textbox.config(state=tk.DISABLED)
        
        tk.Button(
            result_window,
            text="بستن",
            font=('Tahoma', 12),
            bg='#3498db',
            fg='white',
            command=result_window.destroy
        ).pack(pady=10)
        
        # به‌روزرسانی وضعیت
        self.status_label.config(text=f"مسابقه به پایان رسید. برنده: {winner['name']}")
        self.letter_label.config(text="🏆")
        self.timer_label.config(text="مسابقه به پایان رسید")
    
    def reset_game(self):
        """بازنشانی بازی"""
        self.timer_running = False
        self.wait_timer_running = False
        self.game_started = False
        
        # نمایش مجدد فریم دریافت نام
        self.name_frame.pack(pady=10)
        
        # بازنشانی داده‌های بازیکنان
        self.players = []
        for i in range(self.num_players):
            self.players.append({
                'name': f'بازیکن {i+1}',
                'score': 0,
                'total_time': 0,
                'correct_letters': 0,
                'total_letters': 0,
                'history': []
            })
        
        # بازنشانی وضعیت بازی
        self.current_round = 0
        self.current_player = 0
        self.current_letter = ''
        self.start_time = 0
        self.time_left = self.max_time
        self.wait_time_left = self.wait_time
        
        # بازنشانی رابط کاربری
        self.start_button.config(state=tk.NORMAL)
        self.round_label.config(text="دور: 1/5")
        self.player_label.config(text="بازیکن: -")
        self.wait_label.config(text="")
        self.timer_label.config(text=f"زمان باقی‌مانده: {self.max_time} ثانیه", fg='#e74c3c')
        self.letter_label.config(text="")
        self.result_label.config(text="")
        self.entry.delete(0, tk.END)
        self.status_label.config(text="نام بازیکنان را وارد کرده و دکمه 'شروع مسابقه' را کلیک کنید")
        
        # بازنشانی جدول امتیازات
        self.update_scores_table()

def main():
    root = tk.Tk()
    app = TypingSpeedTest(root)
    root.mainloop()

if __name__ == "__main__":
    main()