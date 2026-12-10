"""Gemeinsames Aussehen (Farben, moderne Buttons) und Logo-Handling."""

import os
import time
import tkinter as tk
from tkinter import ttk

RED = "#b5081a"
RED_HOVER = "#cf1a2c"
INK = "#1d1d20"
BG = "#eef0f2"
CARD = "#ffffff"
MUTED = "#6b6f76"
LINE = "#c9ccd1"
GREEN = "#1b6b1b"
FOCUS = "#ffc928"   # sichtbarer Tastaturfokus
BAR_BG = "#1d1d20"  # dunkle Leisten (Menüleiste, Kopfband der Dialoge)
MENU_BG = "#26282c"  # Aufklappmenüs
MENU_FG = "#f2f2f2"

# Dialoge ohne System-Titelleiste anzeigen (Einstellung "Dialoge ohne Fensterrahmen")
FRAMELESS = False
CHIP_COLORS = {"triple": RED, "double": GREEN, "single": "#34373d"}   # Finish-Wege: Triple / Double / Single

ASSET_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
_images = {}  # Referenzen halten, sonst räumt Tk die Bilder ab


def load_image(name):
    """Lädt ein PNG aus assets/ (None, wenn es fehlt oder nicht lesbar ist)."""
    if name in _images:
        return _images[name]
    try:
        img = tk.PhotoImage(file=os.path.join(ASSET_DIR, name))
    except (tk.TclError, OSError):
        img = None
    _images[name] = img
    return img


def set_window_icon(win):
    img = load_image("logo_large.png")
    if img:
        try:
            win.iconphoto(True, img)
        except tk.TclError:
            pass


def place_dialog(win):
    """Größe aus dem fertigen Inhalt berechnen, festsetzen und zentrieren.

    Muss aufgerufen werden, NACHDEM alle Widgets gebaut sind und BEVOR das Fenster angezeigt wird -
    sonst bleibt es auf manchen Fenstermanagern (z. B. labwc) auf der leeren Anfangsgröße stehen.
    """
    if FRAMELESS:
        try:
            win.overrideredirect(True)
        except tk.TclError:
            pass
    win.update_idletasks()
    sw, sh = win.winfo_screenwidth(), win.winfo_screenheight()
    w = min(win.winfo_reqwidth(), sw - 40)
    h = min(win.winfo_reqheight(), sh - 80)
    win.geometry(f"{w}x{h}+{max(0, (sw - w) // 2)}+{max(0, (sh - h) // 2)}")
    win.resizable(False, False)


def fit_window(win, width, height, min_size=(640, 420)):
    """Fenster mit Wunschgröße, aber nie größer als der Bildschirm, zentriert."""
    sw, sh = win.winfo_screenwidth(), win.winfo_screenheight()
    w, h = min(width, sw - 40), min(height, sh - 80)
    win.geometry(f"{w}x{h}+{max(0, (sw - w) // 2)}+{max(0, (sh - h) // 2)}")
    win.minsize(min(min_size[0], w), min(min_size[1], h))


def modal(win):
    """Fenster modal machen (grab schlägt auf manchen Systemen fehl, solange das Fenster nicht sichtbar ist)."""
    try:
        win.wait_visibility()
        win.grab_set()
    except tk.TclError:
        pass
    if FRAMELESS:
        try:
            win.focus_force()       # ohne Fensterrahmen holt sich der Dialog den Tastaturfokus selbst
        except tk.TclError:
            pass
    win.focus_set()


def apply_style(root):
    root.configure(bg=BG)
    root.option_add("*Toplevel.background", BG)
    root.option_add("*Menu.font", ("", 10))
    s = ttk.Style(root)
    try:
        s.theme_use("clam")
    except tk.TclError:
        pass

    s.configure(".", background=BG, foreground=INK, font=("", 10))
    s.configure("TFrame", background=BG)
    s.configure("Card.TFrame", background=CARD)
    s.configure("TLabel", background=BG, foreground=INK)
    s.configure("Muted.TLabel", foreground=MUTED)
    s.configure("Title.TLabel", font=("", 16, "bold"))
    s.configure("Good.TLabel", foreground=GREEN, font=("", 13, "bold"))
    s.configure("TLabelframe", background=BG, bordercolor=LINE, relief="solid", borderwidth=1)
    s.configure("TLabelframe.Label", background=BG, foreground=INK, font=("", 10, "bold"))
    for w in ("TCheckbutton", "TRadiobutton"):
        s.configure(w, background=BG, focuscolor="#555555", indicatorbackground=CARD)
        s.map(w, background=[("active", BG)])

    for w in ("TEntry", "TSpinbox", "TCombobox"):
        s.configure(w, fieldbackground=CARD, bordercolor=LINE, lightcolor=LINE, darkcolor=LINE, padding=6)
        s.map(w, bordercolor=[("focus", RED)], lightcolor=[("focus", RED)], darkcolor=[("focus", RED)])
    s.configure("TSpinbox", arrowsize=14, padding=4)

    def button(style, bg, hover, fg="white", font=("", 10, "bold"), pad=(16, 8)):
        s.configure(style, background=bg, foreground=fg, bordercolor=bg, lightcolor=bg, darkcolor=bg,
                    focuscolor="white", padding=pad, font=font, relief="flat", borderwidth=2)
        # Tastaturfokus: gelber Rahmen, damit man sieht, welcher Button mit Enter/Leertaste ausgelöst wird
        s.map(style,
              background=[("disabled", "#d5d7db"), ("pressed", hover), ("active", hover)],
              bordercolor=[("disabled", "#d5d7db"), ("focus", FOCUS), ("active", hover)],
              lightcolor=[("disabled", "#d5d7db"), ("focus", FOCUS), ("active", hover)],
              darkcolor=[("disabled", "#d5d7db"), ("focus", FOCUS), ("active", hover)],
              foreground=[("disabled", "#9a9da3")])

    button("TButton", "#2b2d31", "#4a4d54")
    button("Accent.TButton", RED, RED_HOVER, font=("", 11, "bold"), pad=(18, 10))
    button("Quick.TButton", "#34373d", "#565a62", font=("", 12, "bold"), pad=(8, 12))
    button("Danger.TButton", "#7a2a31", "#9b3640")
    button("Rest.TButton", "#b86e00", "#d98200", font=("", 12, "bold"), pad=(8, 12))
    button("MiniBad.TButton", "#7a2a31", "#9b3640", font=("", 12, "bold"), pad=(8, 12))
    button("MiniTriple.TButton", RED, RED_HOVER, font=("", 12, "bold"), pad=(8, 12))
    button("Finish.TButton", GREEN, "#238a23", font=("", 12, "bold"), pad=(8, 12))

    s.configure("Treeview", background=CARD, fieldbackground=CARD, foreground=INK, rowheight=28,
                bordercolor=LINE, lightcolor=LINE, darkcolor=LINE, borderwidth=1)
    s.configure("Treeview.Heading", background="#dfe2e6", foreground=INK, font=("", 10, "bold"),
                relief="flat", padding=6)
    s.map("Treeview", background=[("selected", "#f0c4ca")], foreground=[("selected", INK)])
    s.map("Treeview.Heading", background=[("active", "#d0d4d9")])

    s.configure("TNotebook", background=BG, borderwidth=0)
    s.configure("TNotebook.Tab", background="#dfe2e6", foreground=INK, padding=(18, 8), font=("", 10, "bold"),
                borderwidth=0)
    s.map("TNotebook.Tab", background=[("selected", CARD)], foreground=[("selected", RED)])
    s.configure("TScrollbar", background="#c9ccd1", troughcolor=BG, bordercolor=BG, arrowcolor=INK)
    s.configure("Big.Treeview", rowheight=40, font=("", 13))
    s.configure("Stats.Treeview", rowheight=32, font=("", 12))
    enable_keyboard(root)


# --------------------------------------------------------------------------
# Tastaturbedienung (Touchpad-freundlich)
# --------------------------------------------------------------------------

def _radio_move(event, step):
    """Pfeiltasten wechseln zwischen den Auswahlpunkten einer Gruppe (und wählen sie aus)."""
    w = event.widget
    try:
        var = str(w.cget("variable"))
        siblings = [c for c in w.master.winfo_children()
                    if c.winfo_class() == "TRadiobutton" and str(c.cget("variable")) == var]
    except tk.TclError:
        return None
    if len(siblings) < 2 or w not in siblings:
        return None
    nxt = siblings[(siblings.index(w) + step) % len(siblings)]
    nxt.focus_set()
    nxt.invoke()
    return "break"


def enable_keyboard(root):
    """Enter löst fokussierte Buttons aus, Pfeiltasten wechseln Optionen (Radiobuttons)."""
    root.bind_class("TButton", "<Return>", lambda e: (e.widget.invoke(), "break")[1])
    root.bind_class("TButton", "<KP_Enter>", lambda e: (e.widget.invoke(), "break")[1])
    root.bind_class("TCheckbutton", "<Return>", lambda e: (e.widget.invoke(), "break")[1])
    for key, step in (("Up", -1), ("Left", -1), ("Down", 1), ("Right", 1)):
        root.bind_class("TRadiobutton", f"<{key}>", lambda e, st=step: _radio_move(e, st))


def bind_dialog_keys(win, ok=None, cancel=None):
    """Return = bestätigen, Escape = abbrechen."""
    if ok:
        win.bind("<Return>", lambda e: (ok(), "break")[1])
        win.bind("<KP_Enter>", lambda e: (ok(), "break")[1])
    win.bind("<Escape>", lambda e: ((cancel or win.destroy)(), "break")[1])


def tab_moves_focus(text_widget):
    """In mehrzeiligen Textfeldern soll Tab den Fokus weiterbewegen statt ein Tabulatorzeichen einzufügen."""
    text_widget.bind("<Tab>", lambda e: (e.widget.tk_focusNext().focus_set(), "break")[1])
    text_widget.bind("<Shift-Tab>", lambda e: (e.widget.tk_focusPrev().focus_set(), "break")[1])
    text_widget.bind("<ISO_Left_Tab>", lambda e: (e.widget.tk_focusPrev().focus_set(), "break")[1])


# --------------------------------------------------------------------------
# Zahleneingabe: nur Ziffern erlaubt
# --------------------------------------------------------------------------

def digits_only(widget, maxlen=3):
    """Lässt in einem Eingabefeld nur Ziffern zu (Buchstaben und Sonderzeichen werden einfach nicht angenommen)."""
    check = widget.register(lambda proposed: proposed == "" or (proposed.isdigit() and len(proposed) <= maxlen))
    widget.configure(validate="key", validatecommand=(check, "%P"))
    return widget


def num_spinbox(parent, variable, lo, hi, width=5, **kw):
    """Zahlen-Spinbox, die nur Ziffern annimmt."""
    sp = ttk.Spinbox(parent, from_=lo, to=hi, textvariable=variable, width=width, **kw)
    return digits_only(sp, maxlen=len(str(hi)))


def get_int(variable, default, lo=None, hi=None):
    """Zahl aus einer Variablen lesen; bei leerem/ungültigem Feld der Standardwert, sonst auf lo..hi begrenzt."""
    try:
        value = int(variable.get())
    except (tk.TclError, ValueError, TypeError):
        return default
    if lo is not None:
        value = max(lo, value)
    if hi is not None:
        value = min(hi, value)
    return value


# --------------------------------------------------------------------------
# Große, tastaturfreundliche Dialog-Bausteine
# --------------------------------------------------------------------------

def ui_scale(win):
    """Vergrößerungsfaktor für Dialogschriften: 1.0 bei 1080 Pixel Bildschirmhöhe."""
    try:
        return max(0.85, min(2.0, win.winfo_screenheight() / 1080))
    except (tk.TclError, TypeError):
        return 1.0


def scaled_font(win, size, weight="normal"):
    return ("", max(8, round(size * ui_scale(win))), weight)


class ChoiceBar(tk.Frame):
    """Auswahl als Reihe großer Felder (z. B. 1 2 3 4).

    Tastatur: ← → ändert die Auswahl, ↑ ↓ springt zum vorherigen / nächsten Feld des Dialogs.
    Der gelbe Rahmen zeigt, dass die Leiste den Tastaturfokus hat. Mit der Maus: Feld anklicken.
    """

    def __init__(self, parent, values, variable, labels=None, font=None, command=None):
        super().__init__(parent, bg=BG, highlightthickness=4, highlightbackground=BG, highlightcolor=FOCUS,
                         takefocus=1, padx=2, pady=2)
        self.var = variable
        self.command = command
        current = variable.get()
        pairs = list(zip(values, labels or [str(v) for v in values]))
        if current not in values:                       # gespeicherter Wert außerhalb der Liste: ergänzen
            pairs = sorted(pairs + [(current, str(current))], key=lambda p: p[0])
        self.values = [v for v, _ in pairs]
        self.chips = []
        for value, text in pairs:
            lbl = tk.Label(self, text=text, font=font, padx=18, pady=6, cursor="hand2")
            lbl.pack(side="left", padx=3)
            lbl.bind("<Button-1>", lambda e, v=value: self.select(v, focus=True))
            self.chips.append(lbl)
        self.bind("<Left>", lambda e: (self.step(-1), "break")[1])
        self.bind("<Right>", lambda e: (self.step(1), "break")[1])
        self.bind("<Up>", lambda e: (self._move_focus(-1), "break")[1])
        self.bind("<Down>", lambda e: (self._move_focus(1), "break")[1])
        self.bind("<Button-1>", lambda e: self.focus_set())
        self.refresh()

    def _move_focus(self, step):
        target = self.tk_focusNext() if step > 0 else self.tk_focusPrev()
        if target is not None:
            target.focus_set()

    def select(self, value, focus=False):
        if value not in self.values:
            return
        self.var.set(value)
        self.refresh()
        if focus:
            self.focus_set()
        if self.command:
            self.command()

    def step(self, delta):
        try:
            idx = self.values.index(self.var.get())
        except ValueError:
            idx = 0
        self.select(self.values[max(0, min(len(self.values) - 1, idx + delta))])

    def refresh(self):
        current = self.var.get()
        for value, lbl in zip(self.values, self.chips):
            if value == current:
                lbl.configure(bg=RED, fg="white")
            else:
                lbl.configure(bg="#dfe2e6", fg=INK)


# --------------------------------------------------------------------------
# Moderne Menüleiste (ersetzt die graue Standard-Menüleiste von Tk)
# --------------------------------------------------------------------------

class MenuBar(tk.Frame):
    """Dunkle Leiste mit Aufklappmenüs, roter Akzentlinie und Uhr.

    structure: [(Menüname, [(Beschriftung, Tastenkürzel, Funktion[, nur_leiste]) | None])]
    Tastatur: Alt + Anfangsbuchstabe öffnet ein Menü, ↑ ↓ wählen, Enter ausführen, Esc schließen.
    """

    BAR_BG = "#1d1d20"
    HOVER_BG = "#3a3d44"

    def __init__(self, master, structure, font=None, menu_font=None):
        super().__init__(master, bg=self.BAR_BG)
        row = tk.Frame(self, bg=self.BAR_BG)
        row.pack(fill="x")
        tk.Frame(self, bg=RED, height=3).pack(fill="x")          # rote Akzentlinie (Vereinsfarbe)
        self.items = []
        self._open = None
        for name, entries in structure:
            menu = styled_menu(self, menu_font)
            for entry in entries:
                if entry is None:
                    menu.add_separator()
                    continue
                label, keys, cmd = entry[:3]
                menu.add_command(label=f"   {label}         ", accelerator=f"{keys}   " if keys else "", command=cmd)
            lbl = tk.Label(row, text=f"{name}  ▾", font=font, bg=self.BAR_BG, fg="white", padx=18, pady=9,
                           cursor="hand2")
            lbl.pack(side="left")
            idx = len(self.items)
            lbl.bind("<Button-1>", lambda e, i=idx: self.open(i))
            lbl.bind("<Enter>", lambda e, i=idx: self._hover(i, True))
            lbl.bind("<Leave>", lambda e, i=idx: self._hover(i, False))
            menu.bind("<Unmap>", lambda e, i=idx: self._closed(i))
            self.items.append((name, lbl, menu))
        self.clock = tk.Label(row, font=font, bg=self.BAR_BG, fg="#c9ccd1", padx=18)
        self.clock.pack(side="right")
        self._tick()

    def _tick(self):
        self.clock.configure(text=time.strftime("%H:%M"))
        self.after(15000, self._tick)

    def _hover(self, idx, inside):
        if idx != self._open:
            self.items[idx][1].configure(bg=self.HOVER_BG if inside else self.BAR_BG)

    def _closed(self, idx):
        if self._open == idx:
            self._open = None
        self.items[idx][1].configure(bg=self.BAR_BG)

    def open(self, idx):
        """Menü aufklappen (per Klick oder Alt + Buchstabe)."""
        name, lbl, menu = self.items[idx]
        self._open = idx
        lbl.configure(bg=RED)
        x = (lbl.winfo_rootx() or 0)
        y = (lbl.winfo_rooty() or 0) + (lbl.winfo_height() or 0)
        try:
            menu.tk_popup(x, y)
        finally:
            try:
                menu.grab_release()
            except tk.TclError:
                pass

    def open_by_letter(self, letter):
        for i, (name, _, _) in enumerate(self.items):
            if name.lower().startswith(letter.lower()):
                self.open(i)
                return True
        return False


def styled_menu(parent, font=None):
    """Dunkles Aufklappmenü passend zur Menüleiste; Auswahl in Vereinsrot."""
    return tk.Menu(parent, tearoff=0, font=font, bg=MENU_BG, fg=MENU_FG, activebackground=RED,
                   activeforeground="white", disabledforeground="#777b82", bd=0, relief="flat",
                   activeborderwidth=0, selectcolor=MENU_FG)


def small_logo():
    """Logo in halber Größe für Kopfbänder (aus logo_small.png)."""
    key = "logo_small.png@half"
    if key not in _images:
        img = load_image("logo_small.png")
        try:
            _images[key] = img.subsample(2) if img else None
        except (tk.TclError, AttributeError):
            _images[key] = None
    return _images[key]


def dialog_header(win, title, subtitle=None):
    """Dunkles Kopfband oben in einem Dialog: Logo, Titel, rote Akzentlinie (und bei rahmenlosen Dialogen ein ✕)."""
    band = tk.Frame(win, bg=BAR_BG)
    band.pack(side="top", fill="x")
    row = tk.Frame(band, bg=BAR_BG, padx=18, pady=10)
    row.pack(fill="x")
    logo = small_logo()
    if logo:
        tk.Label(row, image=logo, bg=BAR_BG).pack(side="left", padx=(0, 12))
    texts = tk.Frame(row, bg=BAR_BG)
    texts.pack(side="left")
    tk.Label(texts, text=title, font=scaled_font(win, 20, "bold"), bg=BAR_BG, fg="white").pack(anchor="w")
    if subtitle:
        tk.Label(texts, text=subtitle, font=scaled_font(win, 11), bg=BAR_BG, fg="#c9ccd1").pack(anchor="w")
    if FRAMELESS:
        close = tk.Label(row, text="✕", font=scaled_font(win, 16, "bold"), bg=BAR_BG, fg="#c9ccd1", padx=12,
                         cursor="hand2")
        close.pack(side="right")
        close.bind("<Button-1>", lambda e: win.event_generate("<Escape>"))   # wie Esc: abbrechen / schließen
        close.bind("<Enter>", lambda e: close.configure(bg=RED, fg="white"))
        close.bind("<Leave>", lambda e: close.configure(bg=BAR_BG, fg="#c9ccd1"))
        _make_draggable(win, row)
    tk.Frame(band, bg=RED, height=3).pack(fill="x")
    return band


def _make_draggable(win, handle):
    """Rahmenlose Dialoge am Kopfband verschieben."""
    state = {}

    def start(e):
        state["x"], state["y"] = e.x_root - win.winfo_x(), e.y_root - win.winfo_y()

    def move(e):
        if state:
            win.geometry(f"+{e.x_root - state['x']}+{e.y_root - state['y']}")

    for w in (handle,) + tuple(handle.winfo_children()):
        w.bind("<ButtonPress-1>", start, add="+")
        w.bind("<B1-Motion>", move, add="+")
