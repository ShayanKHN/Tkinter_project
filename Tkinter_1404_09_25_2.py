import tkinter as tk
from tkinter import ttk
import random
import time
import threading

class TypingSpeedTest:
    def __init__(self, root):
        self.root = root
        self.root.title("مسابقه سرعت تایپ")
        self.root.geometry("1000x750")
        self.root.configure(bg='#1a1a2e')
        
        self.max_time = 5
        self.rounds = 3
        self.num_players = 3
        self.wait_time = 3
        
        self.players = []
        self.player_names = []
        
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
        self.player_rounds_completed = 0
        
        self.setup_ui()
        
    def setup_ui(self):
        main_container = tk.Frame(self.root, bg='#1a1a2e')
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        left_panel = tk.Frame(main_container, bg='#16213e')
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        right_panel = tk.Frame(main_container, bg='#0f3460')
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        title_label = tk.Label(
            left_panel,
            text="مسابقه تایپ حروف",
            font=('Tahoma', 22, 'bold'),
            bg='#16213e',
            fg='#e94560'
        )
        title_label.pack(pady=15)
        
        self.name_frame = tk.Frame(left_panel, bg='#16213e')
        self.name_frame.pack(pady=10, fill=tk.X, padx=20)
        
        name_title = tk.Label(
            self.name_frame,
            text="نام بازیکنان:",
            font=('Tahoma', 14, 'bold'),
            bg='#16213e',
            fg='#f1f1f1'
        )
        name_title.pack()
        
        self.name_entries = []
        for i in range(self.num_players):
            entry_frame = tk.Frame(self.name_frame, bg='#16213e')
            entry_frame.pack(pady=8, fill=tk.X)
            
            label = tk.Label(
                entry_frame,
                text=f"بازیکن {i+1}:",
                font=('Tahoma', 12),
                bg='#16213e',
                fg='#b8b8b8',
                width=8
            )
            label.pack(side=tk.LEFT)
            
            entry = tk.Entry(
                entry_frame,
                font=('Tahoma', 12),
                width=18,
                bg='#0f3460',
                fg='white',
                insertbackground='white',
                relief=tk.FLAT
            )
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
            entry.insert(0, f"بازیکن {i+1}")
            self.name_entries.append(entry)
        
        control_frame = tk.Frame(left_panel, bg='#16213e')
        control_frame.pack(pady=15)
        
        self.start_button = tk.Button(
            control_frame,
            text="شروع مسابقه",
            font=('Tahoma', 13, 'bold'),
            bg='#00b894',
            fg='white',
            padx=25,
            pady=8,
            relief=tk.RAISED,
            borderwidth=2,
            command=self.start_game
        )
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        reset_button = tk.Button(
            control_frame,
            text="بازنشانی",
            font=('Tahoma', 13),
            bg='#e74c3c',
            fg='white',
            padx=20,
            pady=8,
            relief=tk.RAISED,
            borderwidth=2,
            command=self.reset_game
        )
        reset_button.pack(side=tk.LEFT, padx=5)
        
        game_frame = tk.Frame(left_panel, bg='#16213e')
        game_frame.pack(pady=20, fill=tk.X, padx=20)
        
        info_frame = tk.Frame(game_frame, bg='#0f3460', relief=tk.RIDGE, borderwidth=2)
        info_frame.pack(fill=tk.X, pady=10)
        
        self.round_label = tk.Label(
            info_frame,
            text="دور: 1/3",
            font=('Tahoma', 13),
            bg='#0f3460',
            fg='#f1f1f1'
        )
        self.round_label.pack(side=tk.LEFT, padx=15, pady=8)
        
        self.player_label = tk.Label(
            info_frame,
            text="بازیکن: -",
            font=('Tahoma', 13),
            bg='#0f3460',
            fg='#f1f1f1'
        )
        self.player_label.pack(side=tk.LEFT, padx=15, pady=8)
        
        self.player_progress_label = tk.Label(
            info_frame,
            text="",
            font=('Tahoma', 11),
            bg='#0f3460',
            fg='#b8b8b8'
        )
        self.player_progress_label.pack(side=tk.LEFT, padx=15, pady=8)
        
        self.wait_label = tk.Label(
            info_frame,
            text="",
            font=('Tahoma', 13, 'bold'),
            bg='#0f3460',
            fg='#9b59b6'
        )
        self.wait_label.pack(side=tk.RIGHT, padx=15, pady=8)
        
        self.timer_label = tk.Label(
            game_frame,
            text=f"زمان باقی‌مانده: {self.max_time} ثانیه",
            font=('Tahoma', 16, 'bold'),
            bg='#16213e',
            fg='#e94560'
        )
        self.timer_label.pack(pady=10)
        
        letter_container = tk.Frame(game_frame, bg='#0f3460', height=160, width=160)
        letter_container.pack(pady=15)
        letter_container.pack_propagate(False)
        
        self.letter_label = tk.Label(
            letter_container,
            text="",
            font=('Consolas', 72, 'bold'),
            bg='#0f3460',
            fg='#00b894'
        )
        self.letter_label.place(relx=0.5, rely=0.5, anchor='center')
        
        self.result_label = tk.Label(
            game_frame,
            text="",
            font=('Arial', 48),
            bg='#16213e',
            fg='#00b894'
        )
        self.result_label.pack()
        
        input_frame = tk.Frame(game_frame, bg='#16213e')
        input_frame.pack(pady=15)
        
        tk.Label(
            input_frame,
            text="حرف را تایپ کنید:",
            font=('Tahoma', 12),
            bg='#16213e',
            fg='#b8b8b8'
        ).pack(side=tk.LEFT, padx=5)
        
        self.entry = tk.Entry(
            input_frame,
            font=('Arial', 20),
            width=4,
            justify='center',
            bg='#0f3460',
            fg='white',
            insertbackground='white',
            relief=tk.SUNKEN
        )
        self.entry.pack(side=tk.LEFT, padx=5)
        self.entry.bind('<KeyRelease>', self.check_input_single)
        
        self.status_label = tk.Label(
            left_panel,
            text="نام بازیکنان را وارد کنید",
            font=('Tahoma', 11),
            bg='#16213e',
            fg='#7f8c8d',
            relief=tk.SUNKEN,
            anchor=tk.W,
            padx=10
        )
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X, pady=(10, 0))
        
        stats_title = tk.Label(
            right_panel,
            text="آمار بازیکنان",
            font=('Tahoma', 18, 'bold'),
            bg='#0f3460',
            fg='#e94560'
        )
        stats_title.pack(pady=15)
        
        self.stats_canvas = tk.Canvas(right_panel, bg='#0f3460', highlightthickness=0)
        self.stats_canvas.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.initialize_stats_display()
        
    def initialize_stats_display(self):
        self.stats_canvas.delete("all")
        
        title_y = 30
        self.stats_canvas.create_text(250, title_y, text="آمار بازیکنان", 
                                     font=('Tahoma', 16, 'bold'), fill='#ffffff')
        
        stats = [
            {"title": "امتیاز", "key": "score", "max": 150, "color": "#00b894"},
            {"title": "میانگین زمان", "key": "avg_time", "max": 5, "color": "#3498db"},
            {"title": "دقت", "key": "accuracy", "max": 100, "color": "#9b59b6"},
            {"title": "تعداد صحیح", "key": "correct", "max": 3, "color": "#f39c12"}
        ]
        
        for i, stat in enumerate(stats):
            y_pos = title_y + 40 + i * 70
            
            self.stats_canvas.create_text(50, y_pos, text=stat["title"], 
                                         font=('Tahoma', 12), fill='#b8b8b8', anchor='w')
            
            for player_idx in range(self.num_players):
                x_start = 150 + player_idx * 120
                player_color = ['#e74c3c', '#3498db', '#f1c40f'][player_idx]
                
                value_text = "0"
                if stat["key"] == "avg_time":
                    value_text = "0.00s"
                elif stat["key"] == "accuracy":
                    value_text = "0%"
                elif stat["key"] == "correct":
                    value_text = "0/0"
                
                self.stats_canvas.create_rectangle(
                    x_start-50, y_pos-15, x_start+50, y_pos+10,
                    fill='#1a1a2e', outline=player_color, width=2
                )
                
                self.stats_canvas.create_text(
                    x_start, y_pos-3,
                    text=value_text,
                    font=('Tahoma', 11),
                    fill='white'
                )
                
                if not stat["key"] == "correct":
                    bar_y = y_pos + 25
                    bar_width = 100
                    
                    self.stats_canvas.create_rectangle(
                        x_start-50, bar_y,
                        x_start-50, bar_y + 25,
                        fill=stat["color"],
                        outline=stat["color"]
                    )
                
                if i == 0:
                    name_y = y_pos + 25 + (25 if not stat["key"] == "correct" else 0) + 20
                    self.stats_canvas.create_text(
                        x_start, name_y,
                        text=f"بازیکن {player_idx+1}",
                        font=('Tahoma', 10),
                        fill=player_color
                    )
    
    def update_stats_display(self):
        if not self.players:
            return
            
        self.stats_canvas.delete("all")
        
        title_y = 30
        self.stats_canvas.create_text(250, title_y, text="آمار بازیکنان", 
                                     font=('Tahoma', 16, 'bold'), fill='#ffffff')
        
        stats_data = []
        for player in self.players:
            avg_time = 0
            if player['correct_letters'] > 0:
                avg_time = player['total_time'] / player['correct_letters']
            
            accuracy = 0
            if player['total_letters'] > 0:
                accuracy = (player['correct_letters'] / player['total_letters']) * 100
            
            stats_data.append({
                'name': player['name'],
                'score': player['score'],
                'avg_time': avg_time,
                'accuracy': accuracy,
                'correct': f"{player['correct_letters']}/{player['total_letters']}"
            })
        
        stats_config = [
            {"title": "امتیاز", "key": "score", "max": 150, "color": "#00b894"},
            {"title": "میانگین زمان", "key": "avg_time", "max": 5, "color": "#3498db", "suffix": "s"},
            {"title": "دقت", "key": "accuracy", "max": 100, "color": "#9b59b6", "suffix": "%"},
            {"title": "تعداد صحیح", "key": "correct", "color": "#f39c12", "is_text": True}
        ]
        
        for i, stat in enumerate(stats_config):
            y_pos = title_y + 40 + i * 70
            
            self.stats_canvas.create_text(50, y_pos, text=stat["title"], 
                                         font=('Tahoma', 12), fill='#b8b8b8', anchor='w')
            
            for player_idx in range(self.num_players):
                x_start = 150 + player_idx * 120
                player_color = ['#e74c3c', '#3498db', '#f1c40f'][player_idx]
                
                value = stats_data[player_idx][stat["key"]]
                
                if stat.get("is_text"):
                    value_text = str(value)
                else:
                    suffix = stat.get("suffix", "")
                    if isinstance(value, float):
                        value_text = f"{value:.2f}{suffix}"
                    else:
                        value_text = f"{value}{suffix}"
                
                self.stats_canvas.create_rectangle(
                    x_start-50, y_pos-15, x_start+50, y_pos+10,
                    fill='#1a1a2e', outline=player_color, width=2
                )
                
                self.stats_canvas.create_text(
                    x_start, y_pos-3,
                    text=value_text,
                    font=('Tahoma', 11),
                    fill='white'
                )
                
                if not stat.get("is_text"):
                    bar_y = y_pos + 25
                    bar_width = 100
                    max_value = stat["max"]
                    current_value = value
                    
                    if stat["key"] == "avg_time":
                        current_value = max(0.1, min(max_value, current_value))
                        fill_width = (1 - (current_value / max_value)) * bar_width
                    else:
                        fill_width = min(current_value / max_value, 1) * bar_width
                    
                    self.stats_canvas.create_rectangle(
                        x_start-50, bar_y,
                        x_start-50 + fill_width, bar_y + 25,
                        fill=stat["color"],
                        outline=stat["color"]
                    )
                    
                    self.stats_canvas.create_rectangle(
                        x_start-50, bar_y,
                        x_start+50, bar_y + 25,
                        outline='#34495e',
                        width=1
                    )
                
                if i == 0:
                    name_y = y_pos + 25 + (25 if not stat.get("is_text") else 0) + 20
                    self.stats_canvas.create_text(
                        x_start, name_y,
                        text=stats_data[player_idx]['name'],
                        font=('Tahoma', 11, 'bold'),
                        fill=player_color
                    )
    
    def generate_random_letter(self):
        letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        return random.choice(letters)
    
    def start_game(self):
        self.player_names = []
        for i in range(self.num_players):
            name = self.name_entries[i].get().strip()
            if not name:
                name = f"بازیکن {i+1}"
            self.player_names.append(name)
        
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
        
        self.name_frame.pack_forget()
        
        self.game_started = True
        self.start_button.config(state=tk.DISABLED)
        self.current_round = 1
        self.current_player = 0
        self.player_rounds_completed = 0
        
        self.status_label.config(text="مسابقه شروع شد! آماده باشید...")
        self.update_stats_display()
        self.start_wait_period()
    
    def start_wait_period(self):
        self.wait_timer_running = True
        self.wait_time_left = self.wait_time
        
        current_player_name = self.players[self.current_player]['name']
        
        if self.player_rounds_completed == 0 and self.current_player == 0:
            self.wait_label.config(text=f"شروع: {self.wait_time_left}")
            self.status_label.config(text="آماده باشید! مسابقه به زودی شروع می‌شود...")
            self.player_progress_label.config(text="")
        else:
            if self.current_player == 0:
                self.wait_label.config(text=f"بازیکن بعدی: {self.wait_time_left}")
            else:
                next_player_name = self.players[self.current_player]['name']
                self.wait_label.config(text=f"بازیکن بعدی: {self.wait_time_left}")
            
            progress_text = f"{current_player_name}: دور {self.current_round} از 3"
            self.player_progress_label.config(text=progress_text)
            self.status_label.config(text=f"آماده باشید! نوبت {current_player_name} به زودی شروع می‌شود...")
        
        self.wait_timer_thread = threading.Thread(target=self.run_wait_timer)
        self.wait_timer_thread.start()
    
    def run_wait_timer(self):
        while self.wait_time_left > 0 and self.wait_timer_running:
            time.sleep(1)
            self.wait_time_left -= 1
            self.root.after(0, self.update_wait_display)
            
            if self.wait_time_left <= 0:
                self.root.after(0, self.wait_period_over)
                break
    
    def update_wait_display(self):
        self.wait_label.config(text=f"شروع: {self.wait_time_left}")
        
        if self.wait_time_left <= 1:
            self.wait_label.config(fg='#e74c3c')
        elif self.wait_time_left <= 2:
            self.wait_label.config(fg='#f39c12')
        else:
            self.wait_label.config(fg='#3498db')
    
    def wait_period_over(self):
        self.wait_timer_running = False
        self.wait_label.config(text="")
        self.start_round()
    
    def start_round(self):
        self.round_label.config(text=f"دور: {self.current_round}/3")
        
        current_player = self.players[self.current_player]
        self.player_label.config(text=f"بازیکن: {current_player['name']}")
        self.player_progress_label.config(text=f"دور {self.current_round} از 3")
        
        self.current_letter = self.generate_random_letter()
        self.letter_label.config(text=self.current_letter)
        
        self.entry.delete(0, tk.END)
        self.entry.focus_set()
        self.result_label.config(text="")
        
        self.time_left = self.max_time
        self.start_time = time.time()
        self.timer_running = True
        self.timer_thread = threading.Thread(target=self.run_timer)
        self.timer_thread.start()
        
        self.status_label.config(text=f"{current_player['name']}: حرف '{self.current_letter}' را تایپ کنید (۵ ثانیه)")
    
    def run_timer(self):
        while self.time_left > 0 and self.timer_running:
            time.sleep(0.1)
            elapsed = time.time() - self.start_time
            self.time_left = self.max_time - elapsed
            self.root.after(0, self.update_timer_display)
            
            if self.time_left <= 0:
                self.root.after(0, self.time_up)
                break
    
    def update_timer_display(self):
        time_text = f"زمان باقی‌مانده: {self.time_left:.1f} ثانیه"
        self.timer_label.config(text=time_text)
        
        if self.time_left < 2:
            self.timer_label.config(fg='#e74c3c')
        elif self.time_left < 3:
            self.timer_label.config(fg='#f39c12')
        else:
            self.timer_label.config(fg='#00b894')
    
    def check_input_single(self, event=None):
        if not self.timer_running:
            return
            
        user_input = self.entry.get().strip().upper()
        
        if len(user_input) > 1:
            self.entry.delete(1, tk.END)
            user_input = user_input[0]
            self.entry.delete(0, tk.END)
            self.entry.insert(0, user_input)
        
        if user_input:
            if user_input == self.current_letter:
                response_time = time.time() - self.start_time
                self.show_result("✓", "#00b894")
                self.record_result(True, response_time)
            else:
                self.show_result("✕", "#e74c3c")
                self.record_result(False)
            
            self.timer_running = False
            self.entry.delete(0, tk.END)
            self.root.after(1000, self.next_turn)
    
    def time_up(self):
        if not self.timer_running:
            return
            
        self.timer_running = False
        self.show_result("✕", "#e74c3c")
        self.record_result(False)
        self.entry.delete(0, tk.END)
        self.root.after(1000, self.next_turn)
    
    def show_result(self, symbol, color):
        self.result_label.config(text=symbol, fg=color)
    
    def record_result(self, correct, response_time=None):
        player = self.players[self.current_player]
        player['total_letters'] += 1
        
        if correct and response_time:
            player['correct_letters'] += 1
            player['total_time'] += response_time
            score = max(1, int((self.max_time - response_time) * 20))
            player['score'] += score
            
            player['history'].append({
                'round': self.current_round,
                'letter': self.current_letter,
                'correct': True,
                'time': response_time,
                'score': score
            })
            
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
        
        self.update_stats_display()
    
    def next_turn(self):
        self.letter_label.config(text="")
        self.result_label.config(text="")
        
        self.player_rounds_completed += 1
        
        if self.player_rounds_completed >= self.rounds:
            self.current_player += 1
            self.player_rounds_completed = 0
        
        if self.current_player >= self.num_players:
            self.end_game()
            return
        
        self.current_round = self.player_rounds_completed + 1
        
        self.start_wait_period()
    
    def end_game(self):
        self.timer_running = False
        self.wait_timer_running = False
        self.start_button.config(state=tk.NORMAL)
        
        winner = max(self.players, key=lambda x: x['score'])
        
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
            result_text += f"  میانگین زمان: {avg_time:.2f} ثانیه\n"
            result_text += f"  صحیح: {player['correct_letters']}/{player['total_letters']}\n\n"
        
        result_text += f"🏆 برنده: {winner['name']} 🏆"
        
        result_window = tk.Toplevel(self.root)
        result_window.title("نتایج نهایی")
        result_window.geometry("500x450")
        result_window.configure(bg='#1a1a2e')
        
        tk.Label(
            result_window,
            text="نتایج نهایی",
            font=('Tahoma', 18, 'bold'),
            bg='#1a1a2e',
            fg='#e94560'
        ).pack(pady=20)
        
        result_textbox = tk.Text(
            result_window,
            font=('Tahoma', 12),
            bg='#0f3460',
            fg='white',
            height=18,
            width=50,
            wrap=tk.WORD,
            relief=tk.FLAT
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
        
        self.status_label.config(text=f"مسابقه به پایان رسید. برنده: {winner['name']}")
        self.letter_label.config(text="🏆")
        self.timer_label.config(text="مسابقه به پایان رسید")
        self.round_label.config(text="دور: 3/3")
        self.player_progress_label.config(text="")
    
    def reset_game(self):
        self.timer_running = False
        self.wait_timer_running = False
        self.game_started = False
        
        for entry in self.name_entries:
            entry.delete(0, tk.END)
        
        for i in range(self.num_players):
            self.name_entries[i].insert(0, f"بازیکن {i+1}")
        
        self.name_frame.pack(pady=10, fill=tk.X, padx=20)
        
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
        
        self.current_round = 0
        self.current_player = 0
        self.player_rounds_completed = 0
        self.current_letter = ''
        self.start_time = 0
        self.time_left = self.max_time
        self.wait_time_left = self.wait_time
        
        self.start_button.config(state=tk.NORMAL)
        self.round_label.config(text="دور: 1/3")
        self.player_label.config(text="بازیکن: -")
        self.player_progress_label.config(text="")
        self.wait_label.config(text="")
        self.timer_label.config(text=f"زمان باقی‌مانده: {self.max_time} ثانیه", fg='#e94560')
        self.letter_label.config(text="")
        self.result_label.config(text="")
        self.entry.delete(0, tk.END)
        self.status_label.config(text="نام بازیکنان را وارد کرده و دکمه 'شروع مسابقه' را کلیک کنید")
        
        self.initialize_stats_display()

def main():
    root = tk.Tk()
    app = TypingSpeedTest(root)
    root.mainloop()

if __name__ == "__main__":
    main()