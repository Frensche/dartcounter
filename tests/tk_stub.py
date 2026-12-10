"""Minimaler Tk-Ersatz: Damit lässt sich die Oberflächen-Logik ohne Bildschirm und ohne python3-tk testen.

Wird von tests/test_gui_smoke.py vor dem Import der Programm-Module geladen. Er prüft Abläufe und Logik
(Tasten, Dialogabläufe, Reihenfolge von Größe setzen / Anzeigen), nicht das Aussehen.
"""
import itertools
import os
import sys
import time
import types

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

ORDER = {}      # id(Widget) -> Liste der aufgerufenen Methoden
REG = {}        # registrierte Tcl-Callbacks (z. B. Validierung)
PENDING = []    # after()-Aufträge
LOG = []        # Meldungen von messagebox
_cnt = itertools.count()


class W:
    root = None

    def __init__(self, *a, **k):
        self.master = a[0] if a and isinstance(a[0], W) else None
        self._kw = dict(k)
        self.items = {}
        self.selected = ()
        self._text = ""
        self._alive = True
        ORDER[id(self)] = []

    def _log(self, n):
        ORDER[id(self)].append(n)

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)

        def f(*a, **k):
            self._log(name)
            return () if name in ("winfo_children",) else None
        return f

    def after(self, ms, fn=None, *args):
        PENDING.append((time.time() + ms / 1000, next(_cnt), fn, args))
        return "id"

    def after_cancel(self, i): pass
    def nametowidget(self, n): return W.root
    def register(self, fn):
        name = f"reg{len(REG)}"
        REG[name] = fn
        return name
    def winfo_exists(self): return self._alive
    def winfo_screenwidth(self): return 1920
    def winfo_screenheight(self): return 1080
    def winfo_width(self): return 1920
    def winfo_height(self): return 1080
    def winfo_reqwidth(self): return 560
    def winfo_reqheight(self): return 330
    def winfo_class(self): return "Frame"
    def focus_get(self): return None
    def geometry(self, g=None): self._log("geometry:" + str(g))
    def resizable(self, *a): self._log("resizable")
    def wait_visibility(self): self._log("wait_visibility")
    def grab_set(self): self._log("grab_set")
    def wait_window(self, w): pass
    def destroy(self): self._alive = False
    def configure(self, *a, **k): self._kw.update(k)
    config = configure
    def cget(self, k): return self._kw.get(k)
    def get_children(self): return list(self.items)
    def insert(self, parent, idx, iid=None, values=None, tags=None, **k):
        self.items[iid or f"a{len(self.items)}"] = values
    def delete(self, *a): self.items = {}
    def selection(self): return self.selected
    def selection_set(self, i): self.selected = (i,)
    def current(self, *a): return 0
    def get(self, *a): return self._text
    def create_text(self, *a, **k): return 1
    def create_rectangle(self, *a, **k): return 1
    def create_line(self, *a, **k): return 1
    def create_oval(self, *a, **k): return 1
    def create_window(self, *a, **k): return 1


class Text(W):
    def insert(self, idx, text, *a): self._text = text
    def delete(self, *a): self._text = ""
    def get(self, *a): return self._text + "\n"


class Var:
    def __init__(self, master=None, value=None): self.v = value
    def get(self): return self.v
    def set(self, v): self.v = v


class Font:
    def __init__(self, root=None, family=None, size=10, weight="normal", **k):
        self.size = size
    def configure(self, **k): self.size = k.get("size", self.size)
    def actual(self, key=None): return "Sans"


def pump(seconds=0.5):
    """after()-Aufträge ablaufen lassen."""
    end = time.time() + seconds
    while time.time() < end:
        now = time.time()
        for p in [p for p in PENDING if p[0] <= now]:
            PENDING.remove(p)
            if p[2]:
                p[2](*p[3])
        time.sleep(0.01)


tk = types.ModuleType("tkinter")
for _n in ["Tk", "Toplevel", "Frame", "Label", "Menu", "Canvas"]:
    setattr(tk, _n, type(_n, (W,), {}))
tk.Text = Text
tk.StringVar = tk.IntVar = tk.BooleanVar = Var
tk.PhotoImage = lambda *a, **k: W()
tk.TclError = type("TclError", (Exception,), {})
tk.END = "end"
ttk = types.ModuleType("tkinter.ttk")
for _n in ["Frame", "Label", "Button", "Entry", "Radiobutton", "Checkbutton", "Spinbox", "Scrollbar", "LabelFrame",
           "Treeview", "Style", "Notebook", "Separator", "Combobox"]:
    setattr(ttk, _n, type(_n, (W,), {}))
font = types.ModuleType("tkinter.font")
font.Font = Font
font.nametofont = lambda n: Font()
mb = types.ModuleType("tkinter.messagebox")
for _n in ["showinfo", "showerror", "showwarning"]:
    setattr(mb, _n, (lambda n: lambda *a, **k: LOG.append((n, a[1] if len(a) > 1 else "")))(_n))
mb.askyesno = lambda *a, **k: True
tk.ttk, tk.messagebox, tk.font = ttk, mb, font
sys.modules.update({"tkinter": tk, "tkinter.ttk": ttk, "tkinter.messagebox": mb, "tkinter.font": font})

W.root = tk.Tk()
