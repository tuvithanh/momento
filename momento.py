import tkinter as tk
import calendar
import datetime
import json
import os

# ================= DỮ LIỆU NGÀY LỄ TỰ ĐỘNG NHẬN DIỆN =================
# 1. Lễ lớn cố định Dương lịch (Gạch chân ĐỎ)
MAJOR_HOLIDAYS = {
    (1, 1): "Tết Dương Lịch",
    (4, 30): "Ngày Giải phóng miền Nam, Thống nhất đất nước",
    (5, 1): "Ngày Quốc tế Lao động",
    (9, 2): "Ngày Quốc khánh Việt Nam",
    (12, 25): "Lễ Giáng Sinh",
}

# Lễ lớn Âm lịch quy đổi sẵn sang Dương lịch (Gạch chân ĐỎ)
LUNAR_MAJOR_BY_YEAR = {
    2025: {
        (1, 28): "29 Tết", (1, 29): "Mùng 1 Tết Ất Tỵ",
        (1, 30): "Mùng 2 Tết", (1, 31): "Mùng 3 Tết",
        (4, 7): "Giỗ Tổ Hùng Vương (10/3 ÂL)",
    },
    2026: {
        (2, 16): "29 Tết", (2, 17): "Mùng 1 Tết Bính Ngọ",
        (2, 18): "Mùng 2 Tết", (2, 19): "Mùng 3 Tết",
        (4, 26): "Giỗ Tổ Hùng Vương (10/3 ÂL)",
    },
    2027: {
        (2, 5): "30 Tết", (2, 6): "Mùng 1 Tết Đinh Mùi",
        (2, 7): "Mùng 2 Tết", (2, 8): "Mùng 3 Tết",
        (4, 16): "Giỗ Tổ Hùng Vương (10/3 ÂL)",
    },
    2028: {
        (1, 25): "30 Tết", (1, 26): "Mùng 1 Tết Mậu Thân",
        (1, 27): "Mùng 2 Tết", (1, 28): "Mùng 3 Tết",
        (4, 4): "Giỗ Tổ Hùng Vương (10/3 ÂL)",
    },
    2029: {
        (2, 12): "30 Tết", (2, 13): "Mùng 1 Tết Kỷ Dậu",
        (2, 14): "Mùng 2 Tết", (2, 15): "Mùng 3 Tết",
        (4, 23): "Giỗ Tổ Hùng Vương (10/3 ÂL)",
    },
    2030: {
        (2, 2): "30 Tết", (2, 3): "Mùng 1 Tết Canh Tuất",
        (2, 4): "Mùng 2 Tết", (2, 5): "Mùng 3 Tết",
        (4, 12): "Giỗ Tổ Hùng Vương (10/3 ÂL)",
    },
}

# 2. Ngày kỷ niệm / Sự kiện nhẹ (Gạch chân VÀNG)
MINOR_EVENTS = {
    (2, 14): "Ngày Lễ Tình Nhân (Valentine)",
    (2, 27): "Ngày Thầy thuốc Việt Nam",
    (3, 8): "Ngày Quốc tế Phụ nữ",
    (3, 20): "Ngày Quốc tế Hạnh phúc",
    (3, 26): "Ngày Thành lập Đoàn TNCS HCM",
    (4, 1): "Ngày Cá tháng Tư",
    (4, 22): "Ngày Trái Đất (Earth Day)",
    (5, 19): "Ngày sinh Chủ tịch Hồ Chí Minh",
    (6, 1): "Ngày Quốc tế Thiếu nhi",
    (6, 5): "Ngày Môi trường Thế giới",
    (6, 28): "Ngày Gia đình Việt Nam",
    (7, 27): "Ngày Thương binh - Liệt sĩ",
    (10, 10): "Ngày Giải phóng Thủ đô",
    (10, 13): "Ngày Doanh nhân Việt Nam",
    (10, 20): "Ngày Phụ nữ Việt Nam",
    (10, 31): "Lễ hội Halloween",
    (11, 19): "Ngày Quốc tế Nam giới",
    (11, 20): "Ngày Nhà giáo Việt Nam",
    (12, 22): "Ngày Thành lập QĐND Việt Nam",
}

DATA_FILE = "notes.json"


class ToolTip:
    """Tooltip siêu nhẹ hiển thị khi di chuột qua từng ô ngày."""
    def __init__(self, widget):
        self.widget = widget
        self.tipwindow = None
        self.label = None
        self.current_text = ""

    def show(self, text, x, y, is_dark=False):
        if not text:
            self.hide()
            return
        bg = "#27272a" if is_dark else "#18181b"
        fg = "#f4f4f5"
        if not self.tipwindow:
            self.tipwindow = tw = tk.Toplevel(self.widget)
            tw.wm_overrideredirect(True)
            self.label = tk.Label(
                tw, text=text, justify=tk.LEFT,
                background=bg, foreground=fg,
                relief=tk.SOLID, borderwidth=1,
                font=("Consolas", 9), padx=8, pady=5
            )
            self.label.pack()
        else:
            if self.current_text != text:
                self.label.config(text=text, background=bg, foreground=fg)
        self.current_text = text
        self.tipwindow.wm_geometry(f"+{x + 14}+{y + 14}")

    def hide(self):
        if self.tipwindow:
            self.tipwindow.destroy()
            self.tipwindow = None
            self.label = None
            self.current_text = ""


class MomentoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("momento")
        self.root.resizable(False, False)

        self.today = datetime.date.today()
        self.current_year = self.today.year
        self.selected_date = None
        self.hovered_date = None
        self.is_dark = False
        self.is_adding_note = False
        self.notes = self.load_notes()

        # Lưu tọa độ bounding box của từng ô ngày: {(y, m, d): (x1, y1, x2, y2)}
        self.day_boxes = {}

        self.themes = {
            "light": {
                "bg": "#ffffff",
                "fg": "#111111",
                "sub_fg": "#666666",
                "panel_bg": "#fafafa",
                "border": "#cccccc",
                "today_bg": "#111111",
                "today_fg": "#ffffff",
                "hover_bg": "#eaeaea",
                "select_bg": "#dbeafe",
                "btn_bg": "#f3f4f6",
                "input_bg": "#ffffff",
            },
            "dark": {
                "bg": "#141416",
                "fg": "#e4e4e7",
                "sub_fg": "#8e8e93",
                "panel_bg": "#1c1c1f",
                "border": "#38383d",
                "today_bg": "#e4e4e7",
                "today_fg": "#141416",
                "hover_bg": "#27272a",
                "select_bg": "#2e364f",
                "btn_bg": "#242428",
                "input_bg": "#27272a",
            }
        }

        self.font_month = ("Consolas", 11, "bold")
        self.font_day_hdr = ("Consolas", 10)
        self.font_day = ("Consolas", 10)
        self.font_ui = ("Consolas", 10)

        # Kích thước chuẩn của 1 Canvas chứa toàn bộ 12 tháng
        self.cal_w = 640
        self.cal_h = 695

        self.tooltip = ToolTip(self.root)
        self.build_ui()
        self.apply_theme()
        self.render_year()

    def load_notes(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}

    def save_notes(self):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(self.notes, f, ensure_ascii=False, indent=2)

    def build_ui(self):
        # --- THANH ĐIỀU HƯỚNG TRÊN CÙNG ---
        self.top_bar = tk.Frame(self.root, pady=8, padx=16)
        self.top_bar.pack(fill=tk.X)

        nav_frame = tk.Frame(self.top_bar)
        nav_frame.pack(side=tk.LEFT)

        self.btn_prev = tk.Button(nav_frame, text=" < ", font=self.font_ui, relief=tk.FLAT, command=self.prev_year, cursor="hand2")
        self.btn_prev.pack(side=tk.LEFT)

        self.year_var = tk.StringVar(value=str(self.current_year))
        self.year_entry = tk.Entry(
            nav_frame, textvariable=self.year_var, width=6,
            font=("Consolas", 12, "bold"), justify="center", relief=tk.SOLID, bd=1
        )
        self.year_entry.pack(side=tk.LEFT, padx=6)
        self.year_entry.bind("<Return>", self.on_year_enter)
        self.year_entry.bind("<FocusOut>", self.on_year_enter)

        self.btn_next = tk.Button(nav_frame, text=" > ", font=self.font_ui, relief=tk.FLAT, command=self.next_year, cursor="hand2")
        self.btn_next.pack(side=tk.LEFT)

        self.btn_today = tk.Button(nav_frame, text="Hôm nay", font=("Consolas", 9), relief=tk.FLAT, command=self.go_today, cursor="hand2")
        self.btn_today.pack(side=tk.LEFT, padx=(10, 0))

        # Chú thích 3 màu gạch chân
        legend_frame = tk.Frame(self.top_bar)
        legend_frame.pack(side=tk.LEFT, padx=26)
        self._make_legend(legend_frame, "#ef4444", "Lễ lớn")
        self._make_legend(legend_frame, "#eab308", "Kỷ niệm")
        self._make_legend(legend_frame, "#38bdf8", "Cá nhân")

        # Nút Dark Mode
        self.btn_theme = tk.Button(self.top_bar, text="Dark Mode", font=("Consolas", 9), relief=tk.FLAT, command=self.toggle_theme, cursor="hand2")
        self.btn_theme.pack(side=tk.RIGHT)

        # --- KHUNG CHÍNH ---
        self.main_container = tk.Frame(self.root, padx=16, pady=4)
        self.main_container.pack(fill=tk.BOTH, expand=True)

        # 1 Canvas duy nhất cho toàn bộ lịch 12 tháng -> Không bao giờ bị lag/đen khi đổi năm
        self.cal_canvas = tk.Canvas(self.main_container, width=self.cal_w, height=self.cal_h, highlightthickness=0)
        self.cal_canvas.pack(side=tk.LEFT)
        self.cal_canvas.bind("<Motion>", self.on_canvas_motion)
        self.cal_canvas.bind("<Leave>", self.on_canvas_leave)
        self.cal_canvas.bind("<Button-1>", self.on_canvas_click)

        # --- PANEL BÊN PHẢI (Chỉ hiện khi click vào 1 ngày, giống phác thảo) ---
        self.side_panel = tk.Frame(self.main_container, width=240, relief=tk.SOLID, bd=1, padx=10, pady=10)
        self.side_panel.pack_propagate(False)

        panel_top = tk.Frame(self.side_panel)
        panel_top.pack(fill=tk.X)

        self.btn_plus = tk.Button(
            panel_top, text="+", font=("Consolas", 14, "bold"),
            relief=tk.FLAT, cursor="hand2", command=self.toggle_inline_input, padx=5, pady=0
        )
        self.btn_plus.pack(side=tk.LEFT)

        self.lbl_selected_date = tk.Label(panel_top, text="", font=("Consolas", 10, "bold"))
        self.lbl_selected_date.pack(side=tk.LEFT, padx=8)

        self.btn_close_panel = tk.Button(panel_top, text="×", font=("Consolas", 11), relief=tk.FLAT, cursor="hand2", command=self.close_side_panel)
        self.btn_close_panel.pack(side=tk.RIGHT)

        self.inline_input_frame = tk.Frame(self.side_panel, pady=6)
        self.note_entry = tk.Entry(self.inline_input_frame, font=("Consolas", 9), relief=tk.SOLID, bd=1)
        self.note_entry.pack(fill=tk.X, pady=(0, 4))
        self.note_entry.bind("<Return>", lambda e: self.confirm_add_note())
        self.note_entry.bind("<Escape>", lambda e: self.hide_inline_input())

        self.btn_save_note = tk.Button(self.inline_input_frame, text="Lưu (Enter)", font=("Consolas", 8), relief=tk.FLAT, cursor="hand2", command=self.confirm_add_note)
        self.btn_save_note.pack(side=tk.RIGHT)

        self.lbl_events_info = tk.Label(self.side_panel, text="", font=("Consolas", 9), justify=tk.LEFT, wraplength=215, anchor="w")
        self.lbl_events_info.pack(fill=tk.X, pady=(8, 6))

        self.notes_list_frame = tk.Frame(self.side_panel)
        self.notes_list_frame.pack(fill=tk.BOTH, expand=True)

    def _make_legend(self, parent, color, text):
        f = tk.Frame(parent)
        f.pack(side=tk.LEFT, padx=8)
        c = tk.Canvas(f, width=16, height=3, highlightthickness=0)
        c.create_rectangle(0, 0, 16, 3, fill=color, outline="")
        c.pack(side=tk.LEFT, pady=(2, 0))
        lbl = tk.Label(f, text=text, font=("Consolas", 9))
        lbl.pack(side=tk.LEFT, padx=(4, 0))
        if not hasattr(self, "legend_widgets"):
            self.legend_widgets = []
        self.legend_widgets.append((f, lbl))

    def get_date_info(self, y, m, d):
        majors, minors, customs = [], [], []
        if (m, d) in MAJOR_HOLIDAYS:
            majors.append(MAJOR_HOLIDAYS[(m, d)])
        if y in LUNAR_MAJOR_BY_YEAR and (m, d) in LUNAR_MAJOR_BY_YEAR[y]:
            majors.append(LUNAR_MAJOR_BY_YEAR[y][(m, d)])
        if (m, d) in MINOR_EVENTS:
            minors.append(MINOR_EVENTS[(m, d)])
        key = f"{y:04d}-{m:02d}-{d:02d}"
        if key in self.notes:
            customs.extend(self.notes[key])
        return majors, minors, customs

    def render_year(self):
        c = self.cal_canvas
        c.delete("all")
        self.day_boxes.clear()

        t = self.themes["dark" if self.is_dark else "light"]
        c.configure(bg=t["bg"])
        calendar.setfirstweekday(calendar.SUNDAY)

        col_w = 212
        row_h = 172
        cell_w = 26
        cell_h = 22
        day_abbrs = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]

        for idx in range(12):
            month = idx + 1
            grid_r = idx // 3
            grid_c = idx % 3

            base_x = grid_c * col_w + 14
            base_y = grid_r * row_h + 12

            # Tên tháng căn giữa 7 cột ngày
            month_center_x = base_x + (7 * cell_w) / 2
            c.create_text(month_center_x, base_y, text=calendar.month_name[month], font=self.font_month, fill=t["fg"])

            # Hàng thứ Su Mo Tu We Th Fr Sa
            hdr_y = base_y + 20
            for d_idx, abbr in enumerate(day_abbrs):
                cx = base_x + d_idx * cell_w + cell_w / 2
                c.create_text(cx, hdr_y, text=abbr, font=self.font_day_hdr, fill=t["sub_fg"])

            # Các tuần trong tháng
            month_days = calendar.monthcalendar(self.current_year, month)
            for w_idx, week in enumerate(month_days):
                row_y = hdr_y + 18 + w_idx * cell_h
                for d_idx, day in enumerate(week):
                    if day == 0:
                        continue
                    x1 = base_x + d_idx * cell_w
                    y1 = row_y - cell_h / 2
                    x2 = x1 + cell_w
                    y2 = y1 + cell_h
                    self.day_boxes[(self.current_year, month, day)] = (x1, y1, x2, y2)
                    self._draw_day_cell(c, self.current_year, month, day, x1, y1, x2, y2, t)

    def _draw_day_cell(self, c, y, m, d, x1, y1, x2, y2, t):
        is_today = (y == self.today.year and m == self.today.month and d == self.today.day)
        is_selected = (self.selected_date == (y, m, d))
        is_hovered = (self.hovered_date == (y, m, d))

        if is_today:
            c.create_rectangle(x1 + 3, y1 + 1, x2 - 3, y2 - 3, fill=t["today_bg"], outline="")
            text_color = t["today_fg"]
        elif is_selected:
            c.create_rectangle(x1 + 2, y1 + 1, x2 - 2, y2 - 3, fill=t["select_bg"], outline="")
            text_color = t["fg"]
        elif is_hovered:
            c.create_rectangle(x1 + 2, y1 + 1, x2 - 2, y2 - 3, fill=t["hover_bg"], outline="")
            text_color = t["fg"]
        else:
            text_color = t["fg"]

        cx = (x1 + x2) / 2
        cy = (y1 + y2 - 3) / 2
        c.create_text(cx, cy, text=str(d), font=self.font_day, fill=text_color)

        majors, minors, customs = self.get_date_info(y, m, d)
        colors = []
        if majors:
            colors.append("#ef4444")
        if minors:
            colors.append("#eab308")
        if customs:
            colors.append("#38bdf8")

        if colors:
            line_y = y2 - 1.5
            lx1, lx2 = x1 + 4, x2 - 4
            seg_w = (lx2 - lx1) / len(colors)
            for i, col in enumerate(colors):
                c.create_line(lx1 + i * seg_w, line_y, lx1 + (i + 1) * seg_w, line_y, fill=col, width=2)

    def _hit_test(self, x, y):
        for date_key, (x1, y1, x2, y2) in self.day_boxes.items():
            if x1 <= x <= x2 and y1 <= y <= y2:
                return date_key
        return None

    def on_canvas_motion(self, event):
        hit = self._hit_test(event.x, event.y)
        if hit != self.hovered_date:
            self.hovered_date = hit
            self.render_year()

        if hit:
            self.cal_canvas.config(cursor="hand2")
            y, m, d = hit
            majors, minors, customs = self.get_date_info(y, m, d)
            lines = [f"Ngày {d:02d} tháng {m:02d} năm {y}"]
            for item in majors:
                lines.append(f"• {item}")
            for item in minors:
                lines.append(f"• {item}")
            for item in customs:
                lines.append(f"• {item}")
            self.tooltip.show("\n".join(lines), event.x_root, event.y_root, self.is_dark)
        else:
            self.cal_canvas.config(cursor="")
            self.tooltip.hide()

    def on_canvas_leave(self, event):
        if self.hovered_date is not None:
            self.hovered_date = None
            self.render_year()
        self.tooltip.hide()

    def on_canvas_click(self, event):
        hit = self._hit_test(event.x, event.y)
        if hit:
            self.tooltip.hide()
            self.select_date(*hit)

    def select_date(self, y, m, d):
        self.selected_date = (y, m, d)
        self.hide_inline_input()
        self.render_year()
        self.open_side_panel()

    def open_side_panel(self):
        if not self.selected_date:
            return
        y, m, d = self.selected_date
        if not self.side_panel.winfo_ismapped():
            self.side_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=(12, 0), pady=8)
        self.lbl_selected_date.config(text=f"{d:02d}/{m:02d}/{y}")

        majors, minors, customs = self.get_date_info(y, m, d)
        info_lines = [f"■ {item}" for item in majors] + [f"■ {item}" for item in minors]
        self.lbl_events_info.config(text="\n".join(info_lines) if info_lines else "Không có ngày lễ mặc định.")

        for w in self.notes_list_frame.winfo_children():
            w.destroy()

        t = self.themes["dark" if self.is_dark else "light"]
        key = f"{y:04d}-{m:02d}-{d:02d}"
        for idx, note in enumerate(customs):
            row = tk.Frame(self.notes_list_frame, bg=t["panel_bg"])
            row.pack(fill=tk.X, pady=2)
            tk.Label(row, text=f"• {note}", font=("Consolas", 9), bg=t["panel_bg"], fg="#38bdf8", wraplength=180, justify=tk.LEFT).pack(side=tk.LEFT)
            tk.Button(
                row, text="×", font=("Consolas", 9), relief=tk.FLAT,
                bg=t["panel_bg"], fg=t["sub_fg"], cursor="hand2",
                command=lambda i=idx: self.delete_note(key, i)
            ).pack(side=tk.RIGHT)

    def toggle_inline_input(self):
        if self.is_adding_note:
            self.hide_inline_input()
        else:
            self.is_adding_note = True
            self.inline_input_frame.pack(fill=tk.X, after=self.btn_plus.master)
            self.note_entry.delete(0, tk.END)
            self.note_entry.focus_set()

    def hide_inline_input(self):
        self.is_adding_note = False
        self.inline_input_frame.pack_forget()

    def confirm_add_note(self):
        if not self.selected_date:
            return
        text = self.note_entry.get().strip()
        if text:
            y, m, d = self.selected_date
            key = f"{y:04d}-{m:02d}-{d:02d}"
            self.notes.setdefault(key, []).append(text)
            self.save_notes()
            self.hide_inline_input()
            self.render_year()
            self.open_side_panel()

    def delete_note(self, key, index):
        if key in self.notes and 0 <= index < len(self.notes[key]):
            self.notes[key].pop(index)
            if not self.notes[key]:
                del self.notes[key]
            self.save_notes()
            self.render_year()
            self.open_side_panel()

    def close_side_panel(self):
        self.selected_date = None
        self.hide_inline_input()
        self.side_panel.pack_forget()
        self.render_year()

    def prev_year(self):
        self.current_year -= 1
        self.year_var.set(str(self.current_year))
        self.render_year()

    def next_year(self):
        self.current_year += 1
        self.year_var.set(str(self.current_year))
        self.render_year()

    def go_today(self):
        self.current_year = self.today.year
        self.year_var.set(str(self.current_year))
        self.render_year()

    def on_year_enter(self, event=None):
        val = self.year_var.get().strip()
        if val.isdigit() and 1 <= int(val) <= 9999:
            self.current_year = int(val)
            self.render_year()
        else:
            self.year_var.set(str(self.current_year))

    def toggle_theme(self):
        self.is_dark = not self.is_dark
        self.btn_theme.config(text="Light Mode" if self.is_dark else "Dark Mode")
        self.apply_theme()
        self.render_year()
        if self.selected_date:
            self.open_side_panel()

    def apply_theme(self):
        t = self.themes["dark" if self.is_dark else "light"]
        self.root.configure(bg=t["bg"])
        self.top_bar.configure(bg=t["bg"])
        self.main_container.configure(bg=t["bg"])
        self.cal_canvas.configure(bg=t["bg"])

        for w in [self.btn_prev, self.btn_next, self.btn_today, self.btn_theme]:
            w.configure(bg=t["btn_bg"], fg=t["fg"], activebackground=t["hover_bg"], activeforeground=t["fg"])

        self.year_entry.configure(bg=t["input_bg"], fg=t["fg"], insertbackground=t["fg"])
        self.btn_prev.master.configure(bg=t["bg"])

        if hasattr(self, "legend_widgets"):
            self.legend_widgets[0][0].master.configure(bg=t["bg"])
            for f, lbl in self.legend_widgets:
                f.configure(bg=t["bg"])
                lbl.configure(bg=t["bg"], fg=t["sub_fg"])

        self.side_panel.configure(bg=t["panel_bg"], highlightbackground=t["border"])
        self.btn_plus.master.configure(bg=t["panel_bg"])
        self.btn_plus.configure(bg=t["btn_bg"], fg=t["fg"])
        self.lbl_selected_date.configure(bg=t["panel_bg"], fg=t["fg"])
        self.btn_close_panel.configure(bg=t["panel_bg"], fg=t["sub_fg"])

        self.inline_input_frame.configure(bg=t["panel_bg"])
        self.note_entry.configure(bg=t["input_bg"], fg=t["fg"], insertbackground=t["fg"])
        self.btn_save_note.configure(bg=t["btn_bg"], fg=t["fg"])

        self.lbl_events_info.configure(bg=t["panel_bg"], fg=t["sub_fg"])
        self.notes_list_frame.configure(bg=t["panel_bg"])


if __name__ == "__main__":
    root = tk.Tk()
    app = MomentoApp(root)
    root.mainloop()