import tkinter as tk
from tkinter import filedialog, colorchooser
import calendar
import datetime
import json
import os
import ctypes
from ctypes import wintypes
import random

try:
    from PIL import Image, ImageTk
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

# ================= DỮ LIỆU NGÀY LỄ TỰ ĐỘNG NHẬN DIỆN =================
MAJOR_HOLIDAYS = {
    (1, 1): "Tết Dương Lịch",
    (4, 30): "Ngày Giải phóng miền Nam, Thống nhất đất nước",
    (5, 1): "Ngày Quốc tế Lao động",
    (9, 2): "Ngày Quốc khánh Việt Nam",
    (12, 25): "Lễ Giáng Sinh",
}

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

PRESET_THEMES = {
    "Dark": {
        "bg": "#121214", "title_bg": "#18181b", "fg": "#e4e4e7", "sub_fg": "#8e8e93",
        "panel_bg": "#1a1a1e", "card_bg": "#222227", "border": "#2e2e34",
        "today_bg": "#e4e4e7", "today_fg": "#121214", "hover_bg": "#27272a",
        "select_bg": "#2e364f", "btn_bg": "#242429", "btn_active": "#323238", "input_bg": "#27272a",
    },
    "Light": {
        "bg": "#ffffff", "title_bg": "#f4f4f5", "fg": "#111111", "sub_fg": "#666666",
        "panel_bg": "#fafafa", "card_bg": "#ffffff", "border": "#d4d4d8",
        "today_bg": "#111111", "today_fg": "#ffffff", "hover_bg": "#eaeaea",
        "select_bg": "#dbeafe", "btn_bg": "#e4e4e7", "btn_active": "#d4d4d8", "input_bg": "#ffffff",
    },
    "Dracula": {
        "bg": "#282a36", "title_bg": "#21222c", "fg": "#f8f8f2", "sub_fg": "#6272a4",
        "panel_bg": "#21222c", "card_bg": "#343746", "border": "#44475a",
        "today_bg": "#bd93f9", "today_fg": "#282a36", "hover_bg": "#44475a",
        "select_bg": "#44475a", "btn_bg": "#343746", "btn_active": "#44475a", "input_bg": "#343746",
    },
    "Nord": {
        "bg": "#2e3440", "title_bg": "#242933", "fg": "#eceff4", "sub_fg": "#81a1c1",
        "panel_bg": "#272c36", "card_bg": "#3b4252", "border": "#434c5e",
        "today_bg": "#88c0d0", "today_fg": "#2e3440", "hover_bg": "#3b4252",
        "select_bg": "#4c566a", "btn_bg": "#3b4252", "btn_active": "#4c566a", "input_bg": "#3b4252",
    },
    "Tokyo Night": {
        "bg": "#1a1b26", "title_bg": "#16161e", "fg": "#c0caf5", "sub_fg": "#565f89",
        "panel_bg": "#16161e", "card_bg": "#24283b", "border": "#292e42",
        "today_bg": "#7aa2f7", "today_fg": "#1a1b26", "hover_bg": "#292e42",
        "select_bg": "#33467c", "btn_bg": "#24283b", "btn_active": "#414868", "input_bg": "#24283b",
    },
    "Gruvbox": {
        "bg": "#282828", "title_bg": "#1d2021", "fg": "#ebdbb2", "sub_fg": "#a89984",
        "panel_bg": "#1d2021", "card_bg": "#3c3836", "border": "#504945",
        "today_bg": "#fabd2f", "today_fg": "#282828", "hover_bg": "#3c3836",
        "select_bg": "#504945", "btn_bg": "#3c3836", "btn_active": "#504945", "input_bg": "#3c3836",
    },
    "Matrix Console": {
        "bg": "#080c08", "title_bg": "#0d140d", "fg": "#4ade80", "sub_fg": "#227a42",
        "panel_bg": "#0b110b", "card_bg": "#111c11", "border": "#1b331b",
        "today_bg": "#4ade80", "today_fg": "#080c08", "hover_bg": "#142614",
        "select_bg": "#183618", "btn_bg": "#111f11", "btn_active": "#1b331b", "input_bg": "#0f1a0f",
    },
}

HOLIDAY_THEMES = {
    "noel": {
        "bg": "#141d18", "title_bg": "#1b2821", "fg": "#f3f4f6", "sub_fg": "#86efac",
        "panel_bg": "#18241d", "card_bg": "#223329", "border": "#2f4739",
        "today_bg": "#ef4444", "today_fg": "#ffffff", "hover_bg": "#24382d",
        "select_bg": "#3b2326", "btn_bg": "#223329", "btn_active": "#2f4739", "input_bg": "#1e2e25",
    },
    "tet": {
        "bg": "#211011", "title_bg": "#2b1416", "fg": "#fef3c7", "sub_fg": "#fca5a5",
        "panel_bg": "#261214", "card_bg": "#36191c", "border": "#522328",
        "today_bg": "#facc15", "today_fg": "#211011", "hover_bg": "#3b1b1e",
        "select_bg": "#4d2327", "btn_bg": "#36191c", "btn_active": "#522328", "input_bg": "#301619",
    },
    "halloween": {
        "bg": "#16121c", "title_bg": "#1e1826", "fg": "#ffedd5", "sub_fg": "#fb923c",
        "panel_bg": "#1b1622", "card_bg": "#272030", "border": "#3b304a",
        "today_bg": "#f97316", "today_fg": "#16121c", "hover_bg": "#2c2438",
        "select_bg": "#3d294a", "btn_bg": "#272030", "btn_active": "#3b304a", "input_bg": "#231c2b",
    }
}

DATA_FILE = "notes.json"
CONFIG_FILE = "config.json"


class SmoothToolTip:
    """Tooltip chống giật khi di chuột nhanh qua các ô ngày."""
    def __init__(self, widget):
        self.widget = widget
        self.tipwindow = None
        self.label = None
        self.current_text = ""
        self.current_colors = ("", "")
        self._pending_pos = None
        self._move_scheduled = False

    def show(self, text, x, y, theme):
        if not text:
            self.hide()
            return
        bg = theme["card_bg"]
        fg = theme["fg"]
        if not self.tipwindow:
            self.tipwindow = tw = tk.Toplevel(self.widget)
            tw.wm_overrideredirect(True)
            tw.wm_attributes("-topmost", True)
            self.label = tk.Label(
                tw, text=text, justify=tk.LEFT,
                background=bg, foreground=fg,
                relief=tk.SOLID, borderwidth=1,
                font=("Consolas", 9), padx=8, pady=5
            )
            self.label.pack()
            self.current_text = text
            self.current_colors = (bg, fg)
        else:
            if self.current_text != text or self.current_colors != (bg, fg):
                self.label.config(text=text, background=bg, foreground=fg)
                self.current_text = text
                self.current_colors = (bg, fg)

        self._pending_pos = (x + 14, y + 14)
        if not self._move_scheduled:
            self._move_scheduled = True
            self.widget.after_idle(self._flush_move)

    def _flush_move(self):
        self._move_scheduled = False
        if self.tipwindow and self._pending_pos:
            nx, ny = self._pending_pos
            self.tipwindow.wm_geometry(f"+{nx}+{ny}")

    def hide(self):
        self._pending_pos = None
        if self.tipwindow:
            self.tipwindow.destroy()
            self.tipwindow = None
            self.label = None
            self.current_text = ""


class MomentoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("momento")
        self.root.overrideredirect(True)

        self.today = datetime.date.today()
        self.current_year = self.today.year
        self.selected_date = None
        self.hovered_date = None
        self.editing_note_index = None
        self.is_adding_note = False
        self.show_year_list = False
        self.is_maximized = False
        self.normal_geometry = None

        self.notes = self.load_json(DATA_FILE, {})
        self.config = self.load_config()

        # Mức zoom do người dùng chọn và mức zoom thực tế đang hiển thị (tự co giãn khi mở 1 hoặc 2 panel)
        self.user_preferred_zoom = int(self.config.get("cal_zoom", 100))
        self.cal_zoom = self.user_preferred_zoom

        self.day_boxes = {}
        self.list_card_boxes = []
        self.hover_rect_id = None

        self._cached_bg_path = None
        self._cached_pil_src = None
        self._bg_render_key = None
        self.bg_photo = None

        self._drag_x = 0
        self._drag_y = 0
        self._drag_start_root_x = 0
        self._drag_start_root_y = 0
        self._dragging_from_max = False

        self._resize_mode = None
        self._resize_start_x = 0
        self._resize_start_y = 0
        self._resize_start_w = 0
        self._resize_start_h = 0

        self.base_cal_w = 640
        self.base_cal_h = 688

        self.tooltip = SmoothToolTip(self.root)
        self.build_ui()
        self.apply_theme()
        self.fit_and_center_window()
        self.root.after(20, self.apply_rounded_corners)

    # ================= QUẢN LÝ CONFIG & NOTES =================
    def load_json(self, path, default):
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return default
        return default

    def save_json(self, path, data):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_config(self):
        default_cfg = {
            "theme_name": "Dark",
            "holiday_mode": "auto",
            "bg_image": "",
            "bg_dim": 0.68,
            "cal_zoom": 100,
            "custom_theme": {
                "bg": "#181825", "title_bg": "#11111b", "fg": "#cdd6f4", "sub_fg": "#7f849c",
                "panel_bg": "#1e1e2e", "card_bg": "#313244", "border": "#45475a",
                "today_bg": "#cba6f7", "today_fg": "#11111b", "hover_bg": "#313244",
                "select_bg": "#45475a", "btn_bg": "#313244", "btn_active": "#45475a", "input_bg": "#1e1e2e",
            }
        }
        loaded = self.load_json(CONFIG_FILE, {})
        for k, v in default_cfg.items():
            if k not in loaded:
                loaded[k] = v
        if "custom_theme" in loaded:
            for ck, cv in default_cfg["custom_theme"].items():
                loaded["custom_theme"].setdefault(ck, cv)
        return loaded

    def save_config(self):
        self.save_json(CONFIG_FILE, self.config)

    def detect_active_holiday_effect(self):
        mode = self.config.get("holiday_mode", "auto")
        if mode == "off":
            return None
        if mode in ("noel", "tet", "halloween"):
            return mode

        m, d = self.today.month, self.today.day
        if m == 12 and 15 <= d <= 27:
            return "noel"
        if m == 10 and 24 <= d <= 31:
            return "halloween"
        y = self.today.year
        if y in LUNAR_MAJOR_BY_YEAR:
            for (lm, ld), title in LUNAR_MAJOR_BY_YEAR[y].items():
                if "Tết" in title:
                    tet_date = datetime.date(y, lm, ld)
                    diff = (tet_date - self.today).days
                    if -4 <= diff <= 10:
                        return "tet"
        return None

    def get_active_theme(self):
        holiday_fx = self.detect_active_holiday_effect()
        if holiday_fx and holiday_fx in HOLIDAY_THEMES:
            return HOLIDAY_THEMES[holiday_fx]
        tname = self.config.get("theme_name", "Dark")
        if tname == "Custom Hex":
            return self.config["custom_theme"]
        return PRESET_THEMES.get(tname, PRESET_THEMES["Dark"])

    # ================= TÍNH TOÁN ZOOM & TỰ CO GIÃN KHI MỞ 1 HOẶC 2 PANEL =================
    def get_scaled_cal_metrics(self):
        z = max(55, min(160, self.cal_zoom)) / 100.0
        cal_w = int(round(self.base_cal_w * z))
        cal_h = int(round(self.base_cal_h * z))
        col_w = 212 * z
        row_h = 168 * z
        cell_w = 26 * z
        cell_h = 21 * z
        pad_x = 14 * z
        pad_y = 12 * z
        hdr_off = 19 * z
        week_off = 17 * z
        font_month = ("Consolas", max(7, int(round(11 * z))), "bold")
        font_day_hdr = ("Consolas", max(6, int(round(10 * z))))
        font_day = ("Consolas", max(6, int(round(10 * z))))
        return {
            "z": z, "cal_w": cal_w, "cal_h": cal_h,
            "col_w": col_w, "row_h": row_h, "cell_w": cell_w, "cell_h": cell_h,
            "pad_x": pad_x, "pad_y": pad_y, "hdr_off": hdr_off, "week_off": week_off,
            "font_month": font_month, "font_day_hdr": font_day_hdr, "font_day": font_day,
        }

    def _sync_zoom_controls(self):
        self.zoom_var.set(f"{self.cal_zoom}%")
        if int(self.zoom_slider.get()) != self.cal_zoom:
            self.zoom_slider.set(self.cal_zoom)

    def _auto_fit_calendar_zoom(self, w=None, h=None):
        """Tự động tính % tỉ lệ lịch hợp lý dựa trên số lượng panel (0, 1 hoặc 2) đang mở."""
        if w is None:
            w = self.root.winfo_width()
        if h is None:
            h = self.root.winfo_height()
        if w <= 100 or h <= 100:
            return

        right_edge = w - 14
        if self.show_year_list:
            right_edge -= 295  # 285 panel + 10 gap
        if self.selected_date:
            right_edge -= 255  # 245 panel + 10 gap

        avail_w = max(260, right_edge - 20)
        avail_h = max(320, h - 44 - 36)

        max_fit_w = int((avail_w / self.base_cal_w) * 100)
        max_fit_h = int((avail_h / self.base_cal_h) * 100)
        max_fit = max(55, min(max_fit_w, max_fit_h))

        # Ưu tiên giữ mức zoom người dùng chọn nếu vừa khung; nếu mở 1 hoặc 2 panel làm hẹp chỗ thì tự co lại cho vừa khít
        target_zoom = min(self.user_preferred_zoom, max_fit)
        self.cal_zoom = target_zoom
        self._sync_zoom_controls()

    def set_calendar_zoom(self, new_zoom, update_slider=True):
        val = max(55, min(160, int(round(new_zoom))))
        self.user_preferred_zoom = val
        self.cal_zoom = val
        self.config["cal_zoom"] = val
        self.save_config()
        self.zoom_var.set(f"{val}%")
        if update_slider and int(self.zoom_slider.get()) != val:
            self.zoom_slider.set(val)
        self.redraw_all(high_quality=True)

    def step_zoom(self, delta):
        self.set_calendar_zoom(self.cal_zoom + delta)

    def on_zoom_slider(self, val_str):
        try:
            v = int(float(val_str))
            if v != self.cal_zoom:
                self.cal_zoom = v
                self.user_preferred_zoom = v
                self.zoom_var.set(f"{v}%")
                self.redraw_all(high_quality=True)
        except Exception:
            pass

    def on_zoom_slider_release(self, event=None):
        self.config["cal_zoom"] = self.user_preferred_zoom
        self.save_config()

    def on_zoom_entry_enter(self, event=None):
        raw = self.zoom_var.get().replace("%", "").strip()
        if raw.isdigit():
            self.set_calendar_zoom(int(raw))
        else:
            self.zoom_var.set(f"{self.cal_zoom}%")

    # ================= VÙNG LÀM VIỆC MÀN HÌNH & BO TRÒN =================
    def get_work_area(self):
        try:
            rect = wintypes.RECT()
            ctypes.windll.user32.SystemParametersInfoW(0x0030, 0, ctypes.byref(rect), 0)
            w = rect.right - rect.left
            h = rect.bottom - rect.top
            if w > 100 and h > 100:
                return rect.left, rect.top, w, h
        except Exception:
            pass
        return 0, 0, self.root.winfo_screenwidth(), self.root.winfo_screenheight()

    def apply_rounded_corners(self):
        try:
            self.root.update_idletasks()
            hwnd = ctypes.windll.user32.GetParent(self.root.winfo_id())
            if hwnd == 0:
                hwnd = self.root.winfo_id()
            GWL_EXSTYLE = -20
            WS_EX_APPWINDOW = 0x00040000
            WS_EX_TOOLWINDOW = 0x00000080
            style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
            style = (style & ~WS_EX_TOOLWINDOW) | WS_EX_APPWINDOW
            ctypes.windll.user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style)
            self.root.withdraw()
            self.root.deiconify()

            DWMWA_WINDOW_CORNER_PREFERENCE = 33
            preference = ctypes.c_int(2)
            ctypes.windll.dwmapi.DwmSetWindowAttribute(
                hwnd, DWMWA_WINDOW_CORNER_PREFERENCE,
                ctypes.byref(preference), ctypes.sizeof(preference)
            )
        except Exception:
            pass

    def get_min_required_size(self):
        min_w = 720
        min_h = 560
        return min_w, min_h

    def fit_and_center_window(self):
        m = self.get_scaled_cal_metrics()
        w = max(720, m["cal_w"] + 28)
        h = m["cal_h"] + 78
        wx, wy, ww, wh = self.get_work_area()
        w = min(w, ww)
        h = min(h, wh)
        x = wx + max(0, (ww - w) // 2)
        y = wy + max(0, (wh - h) // 2)
        self.root.geometry(f"{w}x{h}+{x}+{y}")
        self.normal_geometry = self.root.geometry()
        self.redraw_all(high_quality=True)

    def adjust_layout_for_panels(self):
        """Khi bật/tắt 1 hoặc 2 panel: mở rộng nhẹ nếu cửa sổ nhỏ, đồng thời tự động scale % lịch hợp lý."""
        wx, wy, ww, wh = self.get_work_area()
        cur_w = self.root.winfo_width()
        cur_h = self.root.winfo_height()

        if not self.is_maximized:
            panel_count = (1 if self.selected_date else 0) + (1 if self.show_year_list else 0)
            if panel_count == 0:
                target_w = max(720, int(self.base_cal_w * (self.user_preferred_zoom / 100.0)) + 28)
            elif panel_count == 1:
                target_w = max(cur_w, 920)
            else:
                target_w = max(cur_w, 1140)
            target_w = min(ww, target_w)
            self.root.geometry(f"{target_w}x{cur_h}")
            self.root.update_idletasks()
            cur_w = target_w

        self._auto_fit_calendar_zoom(cur_w, cur_h)
        self.redraw_all(high_quality=True)

    # ================= DI CHUYỂN (KÉO TỪ FULL MÀN HÌNH) & RESIZE =================
    def start_move(self, event):
        self._drag_start_root_x = event.x_root
        self._drag_start_root_y = event.y_root
        self._drag_x = event.x_root - self.root.winfo_x()
        self._drag_y = event.y_root - self.root.winfo_y()
        self._dragging_from_max = self.is_maximized

    def do_move(self, event):
        if self._dragging_from_max:
            if abs(event.x_root - self._drag_start_root_x) > 10 or abs(event.y_root - self._drag_start_root_y) > 10:
                self._dragging_from_max = False
                self.is_maximized = False
                self.btn_max.config(text="□")
                if self.normal_geometry:
                    parts = self.normal_geometry.split("+")[0].split("x")
                    rw, rh = int(parts[0]), int(parts[1])
                else:
                    rw, rh = 720, 760
                nx = max(0, event.x_root - rw // 2)
                ny = max(0, event.y_root - 18)
                self._drag_x = rw // 2
                self._drag_y = 18
                self.root.geometry(f"{rw}x{rh}+{nx}+{ny}")
                self._auto_fit_calendar_zoom(rw, rh)
                self.redraw_all(high_quality=True)
            return

        if self.is_maximized:
            return
        self.root.geometry(f"+{event.x_root - self._drag_x}+{event.y_root - self._drag_y}")

    def start_resize(self, event, mode):
        if self.is_maximized:
            self.is_maximized = False
            self.btn_max.config(text="□")
        self._resize_mode = mode
        self._resize_start_x = event.x_root
        self._resize_start_y = event.y_root
        self._resize_start_w = self.root.winfo_width()
        self._resize_start_h = self.root.winfo_height()

    def do_resize(self, event):
        if not self._resize_mode:
            return
        min_w, min_h = self.get_min_required_size()
        new_w = self._resize_start_w
        new_h = self._resize_start_h

        if "e" in self._resize_mode:
            new_w = max(min_w, self._resize_start_w + (event.x_root - self._resize_start_x))
        if "s" in self._resize_mode:
            new_h = max(min_h, self._resize_start_h + (event.y_root - self._resize_start_y))

        self.root.geometry(f"{new_w}x{new_h}")
        self.root.update_idletasks()
        self._auto_fit_calendar_zoom(new_w, new_h)
        self.redraw_all(high_quality=False)

    def stop_resize(self, event):
        if self._resize_mode:
            self._resize_mode = None
            self.normal_geometry = self.root.geometry()
            self.redraw_all(high_quality=True)

    def minimize_window(self):
        self.root.overrideredirect(False)
        self.root.iconify()
        self.root.bind("", self._on_restore_from_minimize)

    def _on_restore_from_minimize(self, event):
        if self.root.state() == "normal":
            self.root.unbind("")
            self.root.overrideredirect(True)
            self.root.after(20, self.apply_rounded_corners)

    def toggle_maximize(self):
        if not self.is_maximized:
            self.normal_geometry = self.root.geometry()
            wx, wy, ww, wh = self.get_work_area()
            self.root.geometry(f"{ww}x{wh}+{wx}+{wy}")
            self.is_maximized = True
            self.btn_max.config(text="❐")
            self._auto_fit_calendar_zoom(ww, wh)
        else:
            if self.normal_geometry:
                self.root.geometry(self.normal_geometry)
                parts = self.normal_geometry.split("+")[0].split("x")
                self._auto_fit_calendar_zoom(int(parts[0]), int(parts[1]))
            self.is_maximized = False
            self.btn_max.config(text="□")
        self.root.after(15, lambda: self.redraw_all(high_quality=True))

    # ================= XÂY DỰNG GIAO DIỆN =================
    def build_ui(self):
        self.main_canvas = tk.Canvas(self.root, highlightthickness=1)
        self.main_canvas.pack(fill=tk.BOTH, expand=True)
        self.main_canvas.bind("<Configure>", self._on_canvas_configure)
        self.main_canvas.bind("<Motion>", self.on_canvas_motion)
        self.main_canvas.bind("<Leave>", self.on_canvas_leave)
        self.main_canvas.bind("<Button-1>", self.on_canvas_click)

        # --- THANH ĐIỀU HƯỚNG TRÊN CÙNG ---
        self.top_bar = tk.Frame(self.main_canvas, pady=7, padx=14)
        self.top_bar.place(x=1, y=1, relwidth=1.0, width=-2)
        self.top_bar.bind("<Button-1>", self.start_move)
        self.top_bar.bind("<B1-Motion>", self.do_move)

        right_controls = tk.Frame(self.top_bar)
        right_controls.pack(side=tk.RIGHT)

        self.btn_list_toggle = tk.Button(
            right_controls, text="≡ Danh sách", font=("Consolas", 9),
            relief=tk.FLAT, padx=8, pady=2, command=self.toggle_year_list, cursor="hand2"
        )
        self.btn_list_toggle.pack(side=tk.LEFT, padx=(0, 6))

        self.btn_gear = tk.Button(
            right_controls, text="⚙", font=("Consolas", 11, "bold"),
            relief=tk.FLAT, padx=8, pady=0, command=self.open_settings_menu, cursor="hand2"
        )
        self.btn_gear.pack(side=tk.LEFT, padx=(0, 10))

        self.btn_min = tk.Button(right_controls, text="—", font=("Consolas", 9, "bold"), relief=tk.FLAT, padx=7, pady=1, command=self.minimize_window, cursor="hand2")
        self.btn_min.pack(side=tk.LEFT, padx=1)

        self.btn_max = tk.Button(right_controls, text="□", font=("Consolas", 9, "bold"), relief=tk.FLAT, padx=7, pady=1, command=self.toggle_maximize, cursor="hand2")
        self.btn_max.pack(side=tk.LEFT, padx=1)

        self.btn_close = tk.Button(right_controls, text="✕", font=("Consolas", 9, "bold"), relief=tk.FLAT, padx=8, pady=1, command=self.root.destroy, cursor="hand2")
        self.btn_close.pack(side=tk.LEFT, padx=(1, 0))
        self.btn_close.bind("<Enter>", lambda e: self.btn_close.config(bg="#ef4444", fg="#ffffff"))
        self.btn_close.bind("<Leave>", lambda e: self._reset_close_btn())

        nav_frame = tk.Frame(self.top_bar)
        nav_frame.pack(side=tk.LEFT)

        self.btn_prev = tk.Button(nav_frame, text="<", font=("Consolas", 10, "bold"), relief=tk.FLAT, padx=7, command=self.prev_year, cursor="hand2")
        self.btn_prev.pack(side=tk.LEFT)

        self.year_var = tk.StringVar(value=str(self.current_year))
        self.year_entry = tk.Entry(
            nav_frame, textvariable=self.year_var, width=6,
            font=("Consolas", 11, "bold"), justify="center", relief=tk.SOLID, bd=1
        )
        self.year_entry.pack(side=tk.LEFT, padx=5)
        self.year_entry.bind("<Return>", self.on_year_enter)
        self.year_entry.bind("<FocusOut>", self.on_year_enter)

        self.btn_next = tk.Button(nav_frame, text=">", font=("Consolas", 10, "bold"), relief=tk.FLAT, padx=7, command=self.next_year, cursor="hand2")
        self.btn_next.pack(side=tk.LEFT)

        today_str = f"Hôm nay: {self.today.strftime('%d/%m/%Y')}"
        self.btn_today = tk.Button(
            nav_frame, text=today_str, font=("Consolas", 9, "bold"),
            relief=tk.FLAT, padx=9, pady=2, command=self.go_today, cursor="hand2"
        )
        self.btn_today.pack(side=tk.LEFT, padx=(10, 0))

        self.legend_frame = tk.Frame(self.top_bar)
        self.legend_frame.pack(side=tk.LEFT, padx=14)
        self.legend_frame.bind("<Button-1>", self.start_move)
        self.legend_frame.bind("<B1-Motion>", self.do_move)
        self._make_legend(self.legend_frame, "#ef4444", "Lễ")
        self._make_legend(self.legend_frame, "#eab308", "Kỷ niệm")
        self._make_legend(self.legend_frame, "#38bdf8", "Cá nhân")

        # --- THANH ZOOM KIỂU WORD Ở GÓC DƯỚI-PHẢI ---
        self.zoom_bar = tk.Frame(self.main_canvas, padx=6, pady=2, relief=tk.SOLID, bd=1)
        self.zoom_bar.place(relx=1.0, rely=1.0, x=-18, y=-6, anchor="se")

        self.btn_zoom_out = tk.Button(
            self.zoom_bar, text="−", font=("Consolas", 9, "bold"),
            relief=tk.FLAT, padx=5, pady=0, cursor="hand2",
            command=lambda: self.step_zoom(-10)
        )
        self.btn_zoom_out.pack(side=tk.LEFT)

        self.zoom_slider = tk.Scale(
            self.zoom_bar, from_=55, to=160, orient=tk.HORIZONTAL,
            showvalue=False, length=88, sliderlength=12, width=8,
            highlightthickness=0, bd=0, cursor="hand2",
            command=self.on_zoom_slider
        )
        self.zoom_slider.set(self.cal_zoom)
        self.zoom_slider.pack(side=tk.LEFT, padx=4)
        self.zoom_slider.bind("<ButtonRelease-1>", self.on_zoom_slider_release)

        self.btn_zoom_in = tk.Button(
            self.zoom_bar, text="+", font=("Consolas", 9, "bold"),
            relief=tk.FLAT, padx=5, pady=0, cursor="hand2",
            command=lambda: self.step_zoom(10)
        )
        self.btn_zoom_in.pack(side=tk.LEFT)

        self.zoom_var = tk.StringVar(value=f"{self.cal_zoom}%")
        self.zoom_entry = tk.Entry(
            self.zoom_bar, textvariable=self.zoom_var, width=5,
            font=("Consolas", 8, "bold"), justify="center", relief=tk.SOLID, bd=1
        )
        self.zoom_entry.pack(side=tk.LEFT, padx=(6, 0))
        self.zoom_entry.bind("<Return>", self.on_zoom_entry_enter)
        self.zoom_entry.bind("<FocusOut>", self.on_zoom_entry_enter)

        # --- PANEL CHI TIẾT NGÀY ĐƯỢC CHỌN ---
        self.side_panel = tk.Frame(self.main_canvas, width=245, relief=tk.SOLID, bd=1, padx=10, pady=10)
        self.side_panel.pack_propagate(False)

        panel_top = tk.Frame(self.side_panel)
        panel_top.pack(fill=tk.X)

        self.btn_plus = tk.Button(
            panel_top, text="+", font=("Consolas", 14, "bold"),
            relief=tk.FLAT, cursor="hand2", command=self.start_add_note, padx=5, pady=0
        )
        self.btn_plus.pack(side=tk.LEFT)

        self.lbl_selected_date = tk.Label(panel_top, text="", font=("Consolas", 10, "bold"))
        self.lbl_selected_date.pack(side=tk.LEFT, padx=8)

        self.btn_close_panel = tk.Button(panel_top, text="×", font=("Consolas", 11), relief=tk.FLAT, cursor="hand2", command=self.close_side_panel)
        self.btn_close_panel.pack(side=tk.RIGHT)

        self.inline_input_frame = tk.Frame(self.side_panel, pady=6)
        self.lbl_input_mode = tk.Label(self.inline_input_frame, text="Thêm ghi chú:", font=("Consolas", 8), anchor="w")
        self.lbl_input_mode.pack(fill=tk.X)

        self.note_entry = tk.Entry(self.inline_input_frame, font=("Consolas", 9), relief=tk.SOLID, bd=1)
        self.note_entry.pack(fill=tk.X, pady=(2, 4))
        self.note_entry.bind("<Return>", lambda e: self.confirm_save_note())
        self.note_entry.bind("<Escape>", lambda e: self.hide_inline_input())

        btn_row = tk.Frame(self.inline_input_frame)
        btn_row.pack(fill=tk.X)
        self.btn_cancel_note = tk.Button(btn_row, text="Hủy", font=("Consolas", 8), relief=tk.FLAT, cursor="hand2", command=self.hide_inline_input)
        self.btn_cancel_note.pack(side=tk.RIGHT, padx=(4, 0))
        self.btn_save_note = tk.Button(btn_row, text="Lưu", font=("Consolas", 8, "bold"), relief=tk.FLAT, cursor="hand2", command=self.confirm_save_note)
        self.btn_save_note.pack(side=tk.RIGHT)

        self.lbl_events_info = tk.Label(self.side_panel, text="", font=("Consolas", 9), justify=tk.LEFT, wraplength=220, anchor="w")
        self.lbl_events_info.pack(fill=tk.X, pady=(8, 6))

        self.notes_list_frame = tk.Frame(self.side_panel)
        self.notes_list_frame.pack(fill=tk.BOTH, expand=True)

        # --- PANEL DANH SÁCH SỰ KIỆN NĂM ---
        self.list_panel = tk.Frame(self.main_canvas, width=285, relief=tk.SOLID, bd=1)
        self.list_panel.pack_propagate(False)

        list_hdr = tk.Frame(self.list_panel, padx=10, pady=8)
        list_hdr.pack(fill=tk.X)
        self.lbl_list_title = tk.Label(list_hdr, text="", font=("Consolas", 10, "bold"))
        self.lbl_list_title.pack(side=tk.LEFT)
        self.btn_close_list = tk.Button(list_hdr, text="×", font=("Consolas", 11), relief=tk.FLAT, cursor="hand2", command=self.toggle_year_list)
        self.btn_close_list.pack(side=tk.RIGHT)

        self.list_canvas = tk.Canvas(self.list_panel, highlightthickness=0)
        self.list_canvas.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))
        self.list_canvas.bind("<MouseWheel>", self._on_list_mousewheel)
        self.list_canvas.bind("<Button-1>", self._on_list_click)
        self.list_canvas.bind("<Motion>", self._on_list_motion)

        # --- VIỀN KÉO RESIZE NGANG (CẠNH PHẢI), DỌC (CẠNH DƯỚI) & XIÊN (GÓC) ---
        self.edge_right = tk.Frame(self.main_canvas, cursor="sb_h_double_arrow", width=5)
        self.edge_right.place(relx=1.0, y=42, relheight=1.0, height=-56, anchor="ne")
        self.edge_right.bind("<Button-1>", lambda e: self.start_resize(e, "e"))
        self.edge_right.bind("<B1-Motion>", self.do_resize)
        self.edge_right.bind("<ButtonRelease-1>", self.stop_resize)

        self.edge_bottom = tk.Frame(self.main_canvas, cursor="sb_v_double_arrow", height=5)
        self.edge_bottom.place(x=0, rely=1.0, relwidth=1.0, width=-16, anchor="sw")
        self.edge_bottom.bind("<Button-1>", lambda e: self.start_resize(e, "s"))
        self.edge_bottom.bind("<B1-Motion>", self.do_resize)
        self.edge_bottom.bind("<ButtonRelease-1>", self.stop_resize)

        self.resize_grip = tk.Label(
            self.main_canvas, text="◢", font=("Consolas", 9),
            cursor="size_nw_se", padx=2, pady=0
        )
        self.resize_grip.place(relx=1.0, rely=1.0, x=-1, y=-1, anchor="se")
        self.resize_grip.bind("<Button-1>", lambda e: self.start_resize(e, "se"))
        self.resize_grip.bind("<B1-Motion>", self.do_resize)
        self.resize_grip.bind("<ButtonRelease-1>", self.stop_resize)

    def _on_canvas_configure(self, event):
        if not self._resize_mode:
            self.redraw_all(high_quality=True)

    # ================= VẼ CACHE NỀN + LỊCH =================
    def _get_cached_source_image(self, bg_path):
        if not (bg_path and os.path.exists(bg_path) and HAS_PIL):
            self._cached_bg_path = None
            self._cached_pil_src = None
            return None
        if self._cached_bg_path != bg_path or self._cached_pil_src is None:
            try:
                self._cached_pil_src = Image.open(bg_path).convert("RGB")
                self._cached_bg_path = bg_path
            except Exception:
                self._cached_pil_src = None
        return self._cached_pil_src

    def _ensure_bg_photo(self, w, h, t, high_quality=True):
        bg_path = self.config.get("bg_image", "")
        dim = self.config.get("bg_dim", 0.68)
        key = (bg_path, w, h, t["bg"], dim, high_quality)
        if self.bg_photo is not None and self._bg_render_key == key:
            return self.bg_photo

        src_img = self._get_cached_source_image(bg_path)
        if src_img is not None:
            try:
                iw, ih = src_img.size
                scale = max(w / iw, h / ih)
                nw, nh = max(1, int(iw * scale)), max(1, int(ih * scale))
                resample = Image.Resampling.LANCZOS if high_quality else Image.Resampling.BILINEAR
                img = src_img.resize((nw, nh), resample)
                left = (nw - w) // 2
                top = (nh - h) // 2
                img = img.crop((left, top, left + w, top + h))

                bg_rgb = self.root.winfo_rgb(t["bg"])
                tint_color = (bg_rgb[0] >> 8, bg_rgb[1] >> 8, bg_rgb[2] >> 8)
                overlay = Image.new("RGB", (w, h), tint_color)
                img = Image.blend(img, overlay, alpha=dim)

                self.bg_photo = ImageTk.PhotoImage(img)
                self._bg_render_key = key
                return self.bg_photo
            except Exception:
                self.bg_photo = None
                self._bg_render_key = None
                return None
        elif bg_path and os.path.exists(bg_path):
            try:
                self.bg_photo = tk.PhotoImage(file=bg_path)
                self._bg_render_key = key
                return self.bg_photo
            except Exception:
                self.bg_photo = None
                self._bg_render_key = None
                return None

        self.bg_photo = None
        self._bg_render_key = None
        return None

    def redraw_all(self, high_quality=True):
        c = self.main_canvas
        w = c.winfo_width()
        h = c.winfo_height()
        if w <= 1 or h <= 1:
            return

        t = self.get_active_theme()
        c.delete("all")
        self.day_boxes.clear()
        c.configure(bg=t["bg"], highlightbackground=t["border"])

        photo = self._ensure_bg_photo(w, h, t, high_quality=high_quality)
        if photo is not None:
            if HAS_PIL and self._cached_pil_src is not None:
                c.create_image(0, 0, image=photo, anchor="nw")
            else:
                c.create_image(w // 2, h // 2, image=photo, anchor="center")

        holiday_fx = self.detect_active_holiday_effect()
        if holiday_fx:
            rng = random.Random(2026)
            if holiday_fx == "noel":
                for _ in range(85):
                    sx = rng.randint(12, max(24, w - 12))
                    sy = rng.randint(44, max(60, h - 36))
                    ch = rng.choice(["*", ".", "❄", "·", "+"])
                    col = "#dcfce7" if ch in ("*", "❄") else "#4ade80"
                    c.create_text(sx, sy, text=ch, font=("Consolas", 9), fill=col)
            elif holiday_fx == "tet":
                for _ in range(80):
                    sx = rng.randint(12, max(24, w - 12))
                    sy = rng.randint(44, max(60, h - 36))
                    ch, col = rng.choice([("✿", "#facc15"), ("❀", "#fb7185"), ("·", "#fde047"), ("*", "#f43f5e")])
                    c.create_text(sx, sy, text=ch, font=("Consolas", 9), fill=col)
            elif holiday_fx == "halloween":
                for _ in range(68):
                    sx = rng.randint(12, max(24, w - 12))
                    sy = rng.randint(44, max(60, h - 36))
                    ch, col = rng.choice([("~", "#a855f7"), ("*", "#f97316"), ("^v^", "#c084fc"), ("·", "#fb923c")])
                    c.create_text(sx, sy, text=ch, font=("Consolas", 9), fill=col)

        top_offset = 44
        bottom_margin = 34
        avail_h = max(300, h - top_offset - bottom_margin)
        right_edge = w - 14

        if self.show_year_list:
            list_w = 285
            right_edge -= list_w
            self.list_panel.place(x=right_edge, y=top_offset + 4, width=list_w, height=avail_h - 4)
            right_edge -= 10
        else:
            self.list_panel.place_forget()

        if self.selected_date:
            side_w = 245
            right_edge -= side_w
            self.side_panel.place(x=right_edge, y=top_offset + 4, width=side_w, height=avail_h - 4)
            right_edge -= 10
        else:
            self.side_panel.place_forget()

        m = self.get_scaled_cal_metrics()
        avail_w = max(100, right_edge - 14)
        cal_offset_x = 14 + max(0, (avail_w - m["cal_w"]) // 2)
        cal_offset_y = top_offset + max(0, (avail_h - m["cal_h"]) // 2)

        self.hover_rect_id = c.create_rectangle(0, 0, 0, 0, fill=t["hover_bg"], outline="", state="hidden")

        calendar.setfirstweekday(calendar.SUNDAY)
        day_abbrs = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]

        for idx in range(12):
            month = idx + 1
            grid_r = idx // 3
            grid_c = idx % 3

            base_x = cal_offset_x + grid_c * m["col_w"] + m["pad_x"]
            base_y = cal_offset_y + grid_r * m["row_h"] + m["pad_y"]

            month_center_x = base_x + (7 * m["cell_w"]) / 2
            c.create_text(month_center_x, base_y, text=calendar.month_name[month], font=m["font_month"], fill=t["fg"])

            hdr_y = base_y + m["hdr_off"]
            for d_idx, abbr in enumerate(day_abbrs):
                cx = base_x + d_idx * m["cell_w"] + m["cell_w"] / 2
                c.create_text(cx, hdr_y, text=abbr, font=m["font_day_hdr"], fill=t["sub_fg"])

            month_days = calendar.monthcalendar(self.current_year, month)
            for w_idx, week in enumerate(month_days):
                row_y = hdr_y + m["week_off"] + w_idx * m["cell_h"]
                for d_idx, day in enumerate(week):
                    if day == 0:
                        continue
                    x1 = base_x + d_idx * m["cell_w"]
                    y1 = row_y - m["cell_h"] / 2
                    x2 = x1 + m["cell_w"]
                    y2 = y1 + m["cell_h"]
                    self.day_boxes[(self.current_year, month, day)] = (x1, y1, x2, y2)
                    self._draw_day_cell(c, self.current_year, month, day, x1, y1, x2, y2, t, m["font_day"])

    def _draw_day_cell(self, c, y, m, d, x1, y1, x2, y2, t, font_day):
        is_today = (y == self.today.year and m == self.today.month and d == self.today.day)
        is_selected = (self.selected_date == (y, m, d))

        if is_today:
            c.create_rectangle(x1 + 3, y1 + 1, x2 - 3, y2 - 3, fill=t["today_bg"], outline="")
            text_color = t["today_fg"]
        elif is_selected:
            c.create_rectangle(x1 + 2, y1 + 1, x2 - 2, y2 - 3, fill=t["select_bg"], outline="")
            text_color = t["fg"]
        else:
            text_color = t["fg"]

        cx = (x1 + x2) / 2
        cy = (y1 + y2 - 3) / 2
        c.create_text(cx, cy, text=str(d), font=font_day, fill=text_color)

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

    # ================= MENU BÁNH RĂNG =================
    def open_settings_menu(self):
        t = self.get_active_theme()
        menu = tk.Menu(
            self.root, tearoff=0,
            bg=t["card_bg"], fg=t["fg"],
            activebackground=t["select_bg"], activeforeground=t["fg"],
            font=("Consolas", 9), bd=1
        )

        theme_menu = tk.Menu(
            menu, tearoff=0,
            bg=t["card_bg"], fg=t["fg"],
            activebackground=t["select_bg"], activeforeground=t["fg"],
            font=("Consolas", 9)
        )
        cur_theme = self.config.get("theme_name", "Dark")
        for name in PRESET_THEMES.keys():
            prefix = "✓ " if cur_theme == name else "  "
            theme_menu.add_command(label=f"{prefix}{name}", command=lambda n=name: self.set_theme_preset(n))
        theme_menu.add_separator()
        prefix_custom = "✓ " if cur_theme == "Custom Hex" else "  "
        theme_menu.add_command(label=f"{prefix_custom}Custom Hex...", command=self.open_custom_hex_dialog)
        menu.add_cascade(label="🎨 Giao diện (Theme)", menu=theme_menu)

        holiday_menu = tk.Menu(
            menu, tearoff=0,
            bg=t["card_bg"], fg=t["fg"],
            activebackground=t["select_bg"], activeforeground=t["fg"],
            font=("Consolas", 9)
        )
        h_modes = [
            ("auto", "Tự động theo ngày lễ"),
            ("off", "Tắt chủ đề ngày lễ"),
            ("noel", "Xem thử: Noel (Tuyết & Thông)"),
            ("tet", "Xem thử: Tết (Hoa Mai & Đèn lồng)"),
            ("halloween", "Xem thử: Halloween (Dơi & Bí)"),
        ]
        cur_h = self.config.get("holiday_mode", "auto")
        for key, label in h_modes:
            prefix = "✓ " if cur_h == key else "  "
            holiday_menu.add_command(label=f"{prefix}{label}", command=lambda k=key: self.set_holiday_mode(k))
        menu.add_cascade(label="✨ Chủ đề Ngày lễ", menu=holiday_menu)

        menu.add_separator()

        bg_menu = tk.Menu(
            menu, tearoff=0,
            bg=t["card_bg"], fg=t["fg"],
            activebackground=t["select_bg"], activeforeground=t["fg"],
            font=("Consolas", 9)
        )
        bg_menu.add_command(label="Chọn ảnh nền toàn app...", command=self.choose_bg_image)
        if self.config.get("bg_image"):
            bg_menu.add_command(label="Tăng độ rõ chữ (Giảm sáng ảnh)", command=lambda: self.adjust_bg_dim(0.1))
            bg_menu.add_command(label="Tăng độ sáng ảnh nền", command=lambda: self.adjust_bg_dim(-0.1))
            bg_menu.add_separator()
            bg_menu.add_command(label="Xóa ảnh nền", command=self.clear_bg_image)
        menu.add_cascade(label="🖼 Ảnh nền (Background)", menu=bg_menu)

        x = self.btn_gear.winfo_rootx()
        y = self.btn_gear.winfo_rooty() + self.btn_gear.winfo_height() + 2
        menu.tk_popup(x, y)

    def set_theme_preset(self, name):
        self.config["theme_name"] = name
        self.save_config()
        self.refresh_all_ui()

    def set_holiday_mode(self, mode):
        self.config["holiday_mode"] = mode
        self.save_config()
        self.refresh_all_ui()

    def choose_bg_image(self):
        filetypes = [("Image files", "*.png *.jpg *.jpeg *.webp *.gif")] if HAS_PIL else [("PNG / GIF", "*.png *.gif")]
        path = filedialog.askopenfilename(title="Chọn ảnh nền cho lịch", filetypes=filetypes)
        if path:
            self.config["bg_image"] = path
            self._cached_bg_path = None
            self._bg_render_key = None
            self.save_config()
            self.refresh_all_ui()

    def adjust_bg_dim(self, delta):
        cur = self.config.get("bg_dim", 0.68)
        self.config["bg_dim"] = max(0.2, min(0.92, round(cur + delta, 2)))
        self._bg_render_key = None
        self.save_config()
        self.redraw_all(high_quality=True)

    def clear_bg_image(self):
        self.config["bg_image"] = ""
        self._cached_bg_path = None
        self._cached_pil_src = None
        self._bg_render_key = None
        self.bg_photo = None
        self.save_config()
        self.redraw_all(high_quality=True)

    def open_custom_hex_dialog(self):
        t = self.get_active_theme()
        win = tk.Toplevel(self.root)
        win.title("Custom Theme (Hex)")
        win.configure(bg=t["panel_bg"], padx=14, pady=12)
        win.resizable(False, False)
        win.transient(self.root)
        win.grab_set()

        fields = [
            ("bg", "Nền chính (Background)"),
            ("title_bg", "Thanh trên cùng"),
            ("fg", "Màu chữ chính"),
            ("sub_fg", "Màu chữ phụ (Thứ)"),
            ("panel_bg", "Nền khung bên phải"),
            ("card_bg", "Nền thẻ danh sách"),
            ("today_bg", "Ô ngày hôm nay"),
            ("today_fg", "Chữ ngày hôm nay"),
            ("select_bg", "Ô ngày đang chọn"),
        ]

        entries = {}
        custom_data = dict(self.config["custom_theme"])

        for key, label_txt in fields:
            row = tk.Frame(win, bg=t["panel_bg"])
            row.pack(fill=tk.X, pady=3)

            tk.Label(row, text=label_txt, width=22, anchor="w", font=("Consolas", 9), bg=t["panel_bg"], fg=t["fg"]).pack(side=tk.LEFT)

            var = tk.StringVar(value=custom_data.get(key, "#181825"))
            ent = tk.Entry(row, textvariable=var, width=10, font=("Consolas", 9), bg=t["input_bg"], fg=t["fg"], insertbackground=t["fg"], relief=tk.SOLID, bd=1)
            ent.pack(side=tk.LEFT, padx=6)

            preview = tk.Button(row, text="  ", width=3, relief=tk.SOLID, bd=1, bg=var.get(), cursor="hand2")
            preview.pack(side=tk.LEFT)

            def pick_color(v=var, p=preview):
                chosen = colorchooser.askcolor(color=v.get(), parent=win)[1]
                if chosen:
                    v.set(chosen)
                    p.config(bg=chosen)

            preview.config(command=pick_color)
            var.trace_add("write", lambda *_, v=var, p=preview: self._safe_update_swatch(v, p))
            entries[key] = var

        def apply_custom():
            for key, var in entries.items():
                val = var.get().strip()
                if val.startswith("#") and len(val) in (4, 7):
                    custom_data[key] = val
            custom_data["hover_bg"] = custom_data["card_bg"]
            custom_data["btn_bg"] = custom_data["card_bg"]
            custom_data["btn_active"] = custom_data["select_bg"]
            custom_data["input_bg"] = custom_data["panel_bg"]
            custom_data["border"] = custom_data["select_bg"]

            self.config["custom_theme"] = custom_data
            self.config["theme_name"] = "Custom Hex"
            self._bg_render_key = None
            self.save_config()
            self.refresh_all_ui()
            win.destroy()

        footer = tk.Frame(win, bg=t["panel_bg"], pady=8)
        footer.pack(fill=tk.X)
        tk.Button(footer, text="Áp dụng & Lưu", font=("Consolas", 9, "bold"), bg=t["today_bg"], fg=t["today_fg"], relief=tk.FLAT, padx=10, pady=3, command=apply_custom, cursor="hand2").pack(side=tk.RIGHT)
        tk.Button(footer, text="Đóng", font=("Consolas", 9), bg=t["btn_bg"], fg=t["fg"], relief=tk.FLAT, padx=10, pady=3, command=win.destroy, cursor="hand2").pack(side=tk.RIGHT, padx=6)

    def _safe_update_swatch(self, var, btn):
        val = var.get().strip()
        if val.startswith("#") and len(val) in (4, 7):
            try:
                btn.config(bg=val)
            except Exception:
                pass

    def refresh_all_ui(self):
        self._bg_render_key = None
        self.apply_theme()
        self.redraw_all(high_quality=True)
        if self.selected_date:
            self.open_side_panel()
        if self.show_year_list:
            self.render_year_list()

    # ================= CÁC HÀM TIỆN ÍCH & DANH SÁCH NĂM =================
    def _make_legend(self, parent, color, text):
        f = tk.Frame(parent)
        f.pack(side=tk.LEFT, padx=6)
        c = tk.Canvas(f, width=14, height=3, highlightthickness=0)
        c.create_rectangle(0, 0, 14, 3, fill=color, outline="")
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

    def toggle_year_list(self):
        self.show_year_list = not self.show_year_list
        t = self.get_active_theme()
        if self.show_year_list:
            self.btn_list_toggle.config(bg=t["select_bg"])
            self.render_year_list()
        else:
            self.btn_list_toggle.config(bg=t["btn_bg"])
        self.adjust_layout_for_panels()

    def _on_list_mousewheel(self, event):
        bbox = self.list_canvas.bbox("all")
        if bbox and (bbox[3] - bbox[1]) > self.list_canvas.winfo_height():
            self.list_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _on_list_motion(self, event):
        cy = self.list_canvas.canvasy(event.y)
        for y1, y2, _, _ in self.list_card_boxes:
            if y1 <= cy <= y2:
                self.list_canvas.config(cursor="hand2")
                return
        self.list_canvas.config(cursor="")

    def _on_list_click(self, event):
        cy = self.list_canvas.canvasy(event.y)
        for y1, y2, m_val, d_val in self.list_card_boxes:
            if y1 <= cy <= y2:
                self.select_date(self.current_year, m_val, d_val)
                return

    def _wrap_text(self, text, max_chars=31):
        words = text.split()
        lines, cur = [], ""
        for w in words:
            if len(cur) + len(w) + (1 if cur else 0) <= max_chars:
                cur = f"{cur} {w}".strip()
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines or [""]

    def render_year_list(self):
        lc = self.list_canvas
        lc.delete("all")
        self.list_card_boxes.clear()

        t = self.get_active_theme()
        self.lbl_list_title.config(text=f"Sự kiện năm {self.current_year}")
        lc.configure(bg=t["panel_bg"])

        y_cursor = 4
        card_w = 264
        total_count = 0

        for month in range(1, 13):
            days_in_month = calendar.monthrange(self.current_year, month)[1]
            month_items = []
            for day in range(1, days_in_month + 1):
                majors, minors, customs = self.get_date_info(self.current_year, month, day)
                if majors or minors or customs:
                    month_items.append((day, majors, minors, customs))

            if not month_items:
                continue

            lc.create_text(4, y_cursor + 8, text=calendar.month_name[month], font=("Consolas", 10, "bold"), fill=t["fg"], anchor="w")
            y_cursor += 22

            for day, majors, minors, customs in month_items:
                total_count += 1
                all_entries = (
                    [(txt, "#ef4444") for txt in majors] +
                    [(txt, "#eab308") for txt in minors] +
                    [(txt, "#38bdf8") for txt in customs]
                )

                wrapped_entries = []
                for txt, col in all_entries:
                    for idx_line, line_txt in enumerate(self._wrap_text(txt, max_chars=32)):
                        prefix = "• " if idx_line == 0 else "  "
                        wrapped_entries.append((f"{prefix}{line_txt}", col))

                card_h = 24 + len(wrapped_entries) * 15 + 6
                y1, y2 = y_cursor, y_cursor + card_h

                lc.create_rectangle(2, y1, card_w, y2, fill=t["card_bg"], outline="")
                lc.create_text(10, y1 + 12, text=f"{day:02d}/{month:02d}", font=("Consolas", 9, "bold"), fill=t["fg"], anchor="w")

                dot_x = card_w - 14
                for cond, col in reversed([(majors, "#ef4444"), (minors, "#eab308"), (customs, "#38bdf8")]):
                    if cond:
                        lc.create_oval(dot_x - 3, y1 + 9, dot_x + 3, y1 + 15, fill=col, outline="")
                        dot_x -= 12

                text_y = y1 + 27
                for line_txt, col in wrapped_entries:
                    lc.create_text(10, text_y, text=line_txt, font=("Consolas", 8), fill=col, anchor="w")
                    text_y += 15

                self.list_card_boxes.append((y1, y2, month, day))
                y_cursor = y2 + 5

        if total_count == 0:
            lc.create_text(card_w // 2, 40, text="Chưa có sự kiện nào.", font=("Consolas", 9), fill=t["sub_fg"])

        lc.configure(scrollregion=(0, 0, card_w, max(y_cursor + 10, 100)))
        lc.yview_moveto(0)

    # ================= TƯƠNG TÁC LỊCH & THÊM / SỬA / XÓA GHI CHÚ =================
    def _hit_test(self, x, y):
        for date_key, (x1, y1, x2, y2) in self.day_boxes.items():
            if x1 <= x <= x2 and y1 <= y <= y2:
                return date_key
        return None

    def on_canvas_motion(self, event):
        hit = self._hit_test(event.x, event.y)
        if hit != self.hovered_date:
            self.hovered_date = hit
            if hit and hit != self.selected_date and not (hit[0] == self.today.year and hit[1] == self.today.month and hit[2] == self.today.day):
                x1, y1, x2, y2 = self.day_boxes[hit]
                self.main_canvas.coords(self.hover_rect_id, x1 + 2, y1 + 1, x2 - 2, y2 - 3)
                self.main_canvas.itemconfigure(self.hover_rect_id, state="normal")
            else:
                self.main_canvas.itemconfigure(self.hover_rect_id, state="hidden")

        if hit:
            if self.main_canvas["cursor"] != "hand2":
                self.main_canvas.config(cursor="hand2")
            y, m, d = hit
            majors, minors, customs = self.get_date_info(y, m, d)
            lines = [f"Ngày {d:02d} tháng {m:02d} năm {y}"]
            for item in majors:
                lines.append(f"• {item}")
            for item in minors:
                lines.append(f"• {item}")
            for item in customs:
                lines.append(f"• {item}")
            self.tooltip.show("\n".join(lines), event.x_root, event.y_root, self.get_active_theme())
        else:
            if self.main_canvas["cursor"] != "":
                self.main_canvas.config(cursor="")
            self.tooltip.hide()

    def on_canvas_leave(self, event):
        self.hovered_date = None
        if self.hover_rect_id:
            self.main_canvas.itemconfigure(self.hover_rect_id, state="hidden")
        self.tooltip.hide()

    def on_canvas_click(self, event):
        hit = self._hit_test(event.x, event.y)
        if hit:
            self.tooltip.hide()
            self.select_date(*hit)

    def select_date(self, y, m, d):
        was_closed = (self.selected_date is None)
        self.selected_date = (y, m, d)
        self.hide_inline_input()
        self.open_side_panel()
        if was_closed:
            self.adjust_layout_for_panels()
        else:
            self.redraw_all(high_quality=True)

    def open_side_panel(self):
        if not self.selected_date:
            return
        y, m, d = self.selected_date
        self.lbl_selected_date.config(text=f"{d:02d}/{m:02d}/{y}")

        majors, minors, customs = self.get_date_info(y, m, d)
        info_lines = [f"■ {item}" for item in majors] + [f"■ {item}" for item in minors]
        self.lbl_events_info.config(text="\n".join(info_lines) if info_lines else "Không có ngày lễ mặc định.")

        for w in self.notes_list_frame.winfo_children():
            w.destroy()

        t = self.get_active_theme()
        key = f"{y:04d}-{m:02d}-{d:02d}"
        for idx, note in enumerate(customs):
            row = tk.Frame(self.notes_list_frame, bg=t["card_bg"], padx=6, pady=4)
            row.pack(fill=tk.X, pady=3)

            tk.Label(
                row, text=f"• {note}", font=("Consolas", 9),
                bg=t["card_bg"], fg="#38bdf8", wraplength=150, justify=tk.LEFT, anchor="w"
            ).pack(side=tk.LEFT, fill=tk.X, expand=True)

            tk.Button(
                row, text="×", font=("Consolas", 9, "bold"), relief=tk.FLAT,
                bg=t["card_bg"], fg=t["sub_fg"], activebackground=t["hover_bg"], activeforeground="#ef4444",
                cursor="hand2", padx=3,
                command=lambda i=idx: self.delete_note(key, i)
            ).pack(side=tk.RIGHT)

            tk.Button(
                row, text="✎", font=("Consolas", 9), relief=tk.FLAT,
                bg=t["card_bg"], fg=t["sub_fg"], activebackground=t["hover_bg"], activeforeground="#eab308",
                cursor="hand2", padx=3,
                command=lambda i=idx, txt=note: self.start_edit_note(i, txt)
            ).pack(side=tk.RIGHT)

    def start_add_note(self):
        if self.is_adding_note and self.editing_note_index is None:
            self.hide_inline_input()
            return
        self.editing_note_index = None
        self.is_adding_note = True
        self.lbl_input_mode.config(text="Thêm ghi chú mới:")
        self.inline_input_frame.pack(fill=tk.X, after=self.btn_plus.master)
        self.note_entry.delete(0, tk.END)
        self.note_entry.focus_set()

    def start_edit_note(self, index, old_text):
        self.editing_note_index = index
        self.is_adding_note = True
        self.lbl_input_mode.config(text="Chỉnh sửa ghi chú:")
        self.inline_input_frame.pack(fill=tk.X, after=self.btn_plus.master)
        self.note_entry.delete(0, tk.END)
        self.note_entry.insert(0, old_text)
        self.note_entry.select_range(0, tk.END)
        self.note_entry.focus_set()

    def hide_inline_input(self):
        self.is_adding_note = False
        self.editing_note_index = None
        self.inline_input_frame.pack_forget()

    def confirm_save_note(self):
        if not self.selected_date:
            return
        text = self.note_entry.get().strip()
        if not text:
            return
        y, m, d = self.selected_date
        key = f"{y:04d}-{m:02d}-{d:02d}"

        if self.editing_note_index is not None and key in self.notes and 0 <= self.editing_note_index < len(self.notes[key]):
            self.notes[key][self.editing_note_index] = text
        else:
            self.notes.setdefault(key, []).append(text)

        self.save_json(DATA_FILE, self.notes)
        self.hide_inline_input()
        self.redraw_all(high_quality=True)
        self.open_side_panel()
        if self.show_year_list:
            self.render_year_list()

    def delete_note(self, key, index):
        if key in self.notes and 0 <= index < len(self.notes[key]):
            self.notes[key].pop(index)
            if not self.notes[key]:
                del self.notes[key]
            self.save_json(DATA_FILE, self.notes)
            if self.editing_note_index == index:
                self.hide_inline_input()
            self.redraw_all(high_quality=True)
            self.open_side_panel()
            if self.show_year_list:
                self.render_year_list()

    def close_side_panel(self):
        self.selected_date = None
        self.hide_inline_input()
        self.adjust_layout_for_panels()

    def prev_year(self):
        self.current_year -= 1
        self.year_var.set(str(self.current_year))
        self.redraw_all(high_quality=True)
        if self.show_year_list:
            self.render_year_list()

    def next_year(self):
        self.current_year += 1
        self.year_var.set(str(self.current_year))
        self.redraw_all(high_quality=True)
        if self.show_year_list:
            self.render_year_list()

    def go_today(self):
        self.current_year = self.today.year
        self.year_var.set(str(self.current_year))
        self.select_date(self.today.year, self.today.month, self.today.day)
        if self.show_year_list:
            self.render_year_list()

    def on_year_enter(self, event=None):
        val = self.year_var.get().strip()
        if val.isdigit() and 1 <= int(val) <= 9999:
            self.current_year = int(val)
            self.redraw_all(high_quality=True)
            if self.show_year_list:
                self.render_year_list()
        else:
            self.year_var.set(str(self.current_year))

    def _reset_close_btn(self):
        t = self.get_active_theme()
        self.btn_close.config(bg=t["title_bg"], fg=t["fg"])

    def apply_theme(self):
        t = self.get_active_theme()
        self.root.configure(bg=t["bg"])
        self.main_canvas.configure(bg=t["bg"], highlightbackground=t["border"])
        self.top_bar.configure(bg=t["title_bg"])
        self.edge_right.configure(bg=t["bg"])
        self.edge_bottom.configure(bg=t["bg"])
        self.resize_grip.configure(bg=t["bg"], fg=t["sub_fg"])

        self.zoom_bar.configure(bg=t["title_bg"], highlightbackground=t["border"])
        self.btn_zoom_out.configure(bg=t["btn_bg"], fg=t["fg"], activebackground=t["btn_active"], activeforeground=t["fg"])
        self.btn_zoom_in.configure(bg=t["btn_bg"], fg=t["fg"], activebackground=t["btn_active"], activeforeground=t["fg"])
        self.zoom_slider.configure(bg=t["title_bg"], troughcolor=t["input_bg"], activebackground=t["today_bg"])
        self.zoom_entry.configure(bg=t["input_bg"], fg=t["fg"], insertbackground=t["fg"])

        self.btn_prev.master.configure(bg=t["title_bg"])
        self.btn_list_toggle.master.configure(bg=t["title_bg"])

        for w in [self.btn_prev, self.btn_next, self.btn_today, self.btn_gear]:
            w.configure(bg=t["btn_bg"], fg=t["fg"], activebackground=t["btn_active"], activeforeground=t["fg"])

        self.btn_list_toggle.configure(
            bg=t["select_bg"] if self.show_year_list else t["btn_bg"],
            fg=t["fg"], activebackground=t["btn_active"], activeforeground=t["fg"]
        )

        for w in [self.btn_min, self.btn_max, self.btn_close]:
            w.configure(bg=t["title_bg"], fg=t["fg"], activebackground=t["btn_active"], activeforeground=t["fg"])

        self.year_entry.configure(bg=t["input_bg"], fg=t["fg"], insertbackground=t["fg"])

        if hasattr(self, "legend_widgets"):
            self.legend_frame.configure(bg=t["title_bg"])
            for f, lbl in self.legend_widgets:
                f.configure(bg=t["title_bg"])
                lbl.configure(bg=t["title_bg"], fg=t["sub_fg"])

        self.side_panel.configure(bg=t["panel_bg"], highlightbackground=t["border"])
        self.btn_plus.master.configure(bg=t["panel_bg"])
        self.btn_plus.configure(bg=t["btn_bg"], fg=t["fg"])
        self.lbl_selected_date.configure(bg=t["panel_bg"], fg=t["fg"])
        self.btn_close_panel.configure(bg=t["panel_bg"], fg=t["sub_fg"])

        self.inline_input_frame.configure(bg=t["panel_bg"])
        self.lbl_input_mode.configure(bg=t["panel_bg"], fg=t["sub_fg"])
        self.note_entry.configure(bg=t["input_bg"], fg=t["fg"], insertbackground=t["fg"])
        self.btn_save_note.configure(bg=t["today_bg"], fg=t["today_fg"])
        self.btn_cancel_note.configure(bg=t["btn_bg"], fg=t["fg"])
        self.btn_cancel_note.master.configure(bg=t["panel_bg"])

        self.lbl_events_info.configure(bg=t["panel_bg"], fg=t["sub_fg"])
        self.notes_list_frame.configure(bg=t["panel_bg"])

        self.list_panel.configure(bg=t["panel_bg"], highlightbackground=t["border"])
        self.lbl_list_title.master.configure(bg=t["panel_bg"])
        self.lbl_list_title.configure(bg=t["panel_bg"], fg=t["fg"])
        self.btn_close_list.configure(bg=t["panel_bg"], fg=t["sub_fg"])
        self.list_canvas.configure(bg=t["panel_bg"])


if __name__ == "__main__":
    root = tk.Tk()
    app = MomentoApp(root)
    root.mainloop()