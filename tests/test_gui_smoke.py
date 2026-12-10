"""Ablauf-Tests der Oberfläche mit einem Tk-Ersatz (kein Bildschirm nötig):  python3 tests/test_gui_smoke.py

Geprüft werden Abläufe und Logik der Fenster (Tasten, Dialogfolgen, Eingabeprüfung), nicht das Aussehen.
"""
import os
import sys
import types

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tk_stub import LOG, ORDER, REG, W, pump, tk  # noqa: E402  (muss vor den Programm-Modulen geladen werden)

import config  # noqa: E402
config.save_config = lambda cfg, path=None: None          # echte Einstellungen nicht anfassen

import dartcounter as dc  # noqa: E402
import game_dialogs as gd  # noqa: E402
import lock  # noqa: E402
import minigame_ui as mu  # noqa: E402
import theme  # noqa: E402
import tournament_ui as ui  # noqa: E402
from engine import Player  # noqa: E402
from minigames import create_game  # noqa: E402

SETUP = {"names": ["Anna", "Ben"], "handicaps": [0, 0], "start_score": 501, "double_out": True, "legs_to_win": 1}


class Fixed:
    """Ersatz-Dialog mit festem Ergebnis."""
    result = None

    def __init__(self, *a, **k):
        pass


def fixed(result):
    return type("FixedDialog", (Fixed,), {"result": result})


def test_digits_only():
    e = tk.ttk.Entry(W.root)
    theme.digits_only(e, 3)
    check = REG[e.cget("validatecommand")[0]]
    assert check("") and check("7") and check("180")
    assert not check("1800") and not check("a") and not check("1a") and not check("-5")


def test_dialogs_set_size_before_showing():
    """Jeder Dialog setzt seine Größe, bevor er angezeigt wird (sonst bleibt er auf manchen Systemen winzig)."""
    p1, p2 = Player("Anna"), Player("Ben")
    p1.add_turn(1, 81, 2, False, 81, finish=True)
    p1.legs_won = 1
    cfg = {"start_score": 501, "fkeys": list(config.DEFAULT_FKEYS), "last_names": ["A", "B"]}
    makers = {
        "NewGameDialog": lambda: gd.NewGameDialog(W.root, cfg),
        "SettingsDialog": lambda: gd.SettingsDialog(W.root, cfg, lambda: None),
        "StartOrderDialog": lambda: gd.StartOrderDialog(W.root, ["A", "B"]),
        "MainMenuDialog": lambda: gd.MainMenuDialog(W.root, [("g", "l", "k", lambda: None)]),
        "DartsDialog": lambda: gd.DartsDialog(W.root, "Anna", 100, [2, 3]),
        "StatsDialog": lambda: gd.StatsDialog(W.root, [p1, p2], p1),
        "HandicapDialog": lambda: ui.HandicapDialog(W.root, [("A", 0), ("B", 50)], 501),
        "NewTournamentDialog": lambda: ui.NewTournamentDialog(W.root, cfg),
        "ConnectDialog": lambda: ui.ConnectDialog(W.root, {}),
        "PasswordDialog": lambda: lock.PasswordDialog(W.root, {}, "x"),
        "MiniGameSetupDialog": lambda: mu.MiniGameSetupDialog(W.root, cfg),
        "MiniResultDialog": lambda: mu.MiniResultDialog(W.root, create_game("highscore", ["A", "B"])),
    }
    for name, make in makers.items():
        calls = ORDER[id(make())]
        geo = next((i for i, c in enumerate(calls) if c.startswith("geometry:")), None)
        vis = next((i for i, c in enumerate(calls) if c == "wait_visibility"), None)
        assert geo is not None and vis is not None and geo < vis, (name, calls)


def test_choice_bar():
    v = tk.IntVar(value=501)
    calls = []
    bar = theme.ChoiceBar(W.root, [301, 501, 701], v, command=lambda: calls.append(v.get()))
    bar.step(1)
    bar.step(1)
    assert v.get() == 701                                   # bleibt am Ende stehen
    bar.step(-2)
    assert v.get() == 301 and calls == [701, 701, 301]
    assert [c.cget("bg") for c in bar.chips] == [theme.RED, "#dfe2e6", "#dfe2e6"]
    legs = tk.IntVar(value=21)
    assert theme.ChoiceBar(W.root, gd.NewGameDialog.LEG_CHOICES, legs).values[-1] == 21


def test_start_dialog_keyboard():
    cfg = {"last_names": ["Anna", "Ben", "Cem"], "last_handicaps": [0, 80, 0], "last_players": 2, "start_score": 501}
    d = gd.NewGameDialog(W.root, cfg)
    assert d.num_players.get() == 2 and d.use_hc.get() is True
    assert d._count_key(3) == "break" and d.num_players.get() == 3 and d.name_vars[2].get() == "Cem"
    d._set_count(1)
    assert d.num_players.get() == 1
    entry = d.rows[0][1]
    entry.winfo_class = lambda: "TEntry"
    d.focus_get = lambda: entry                             # beim Tippen im Namensfeld gehört die Ziffer dem Feld
    assert d._count_key(4) is None and d.num_players.get() == 1
    d.focus_get = lambda: None
    d._count_key(2)
    assert d.rows[1][3].cget("text") == "startet mit 421"
    d._on_start()
    assert d.result == {"names": ["Anna", "Ben"], "handicaps": [0, 80], "start_score": 501, "double_out": True,
                        "legs_to_win": 1}, d.result
    # gleiche Namen / zu hohe Vorgabe werden abgelehnt
    d2 = gd.NewGameDialog(W.root, cfg)
    d2.name_vars[1].set("anna")
    d2._on_start()
    assert d2.result is None


def test_start_order_enter_tosses_coin():
    so = gd.StartOrderDialog(W.root, ["Anna", "Ben"])
    so._start()
    assert so._tossing and so.result is None
    pump(2.4)
    assert so.var.get() == so.winner and not so._tossing
    so._start()
    assert so.result == so.winner


def make_app():
    dc.StartOrderDialog = fixed(0)
    app = dc.DartCounterApp(W.root, kiosk=False)
    app.start_game(dict(SETUP))
    return app


def test_x01_input():
    app = make_app()
    a, b = app.players
    texts = [btn.cget("text") for btn in app.fkey_btns]
    assert texts[:8] == ["F1\n0", "F2\n26", "F3\n41", "F4\n45", "F5\n60", "F6\n81", "F7\n85", "F8\n100"]
    app.submit_fkey(1)
    assert a.score == 475 and app.current_idx == 1
    app.submit_fkey(0)
    app.entry_var.set("100")
    app.submit_manual()
    assert a.score == 375
    for bad in (179, 163, 181):                             # unmögliche Aufnahmen
        app.submit_score(bad)
        assert a.score == 375 and app.current_idx == 1
    # Rest ohne Enter
    b.score = 100
    app.toggle_rest()
    app.entry_var.set("13")
    app._rest_key()
    assert b.score == 13 and not app.rest_mode
    a.score = 100
    app.toggle_rest()
    app.entry_var.set("4")
    app._rest_key()
    assert a.score == 100 and app._rest_job is not None     # könnte noch 40/45 werden
    pump(1.4)
    assert a.score == 4
    # Finish-Tasten
    b.score = 100
    app.finish_with(1)
    assert b.score == 100                                   # 100 nicht mit 1 Dart
    asked = []

    class Darts(Fixed):
        def __init__(self, master, name, score, options):
            asked.append((score, list(options)))
            self.result = 3
    dc.DartsDialog = Darts
    dc.StatsDialog = fixed("close")
    app.entry_var.set("100")
    app.submit_manual()                                     # direktes Finish -> Rückfrage nach Darts
    assert asked == [(100, [2, 3])] and b.turns[-1]["darts"] == 3 and app.match_over
    app.undo()
    assert not app.match_over and b.score == 100


def test_stats_and_rematch():
    app = make_app()
    dc.StatsDialog = fixed("rematch")
    app.players[0].score = 40
    app.finish_with(1)
    assert [p.score for p in app.players] == [501, 501] and app.players[0].legs_won == 0
    assert app.cfg["last_names"] == ["Anna", "Ben"]


def test_minigames_integration():
    app = make_app()

    def run(key, options=None):
        dc.MiniGameSetupDialog = fixed({"key": key, "names": ["Anna", "Ben"], "options": options or {}})
        app.open_minigames()
        assert app.mini is not None and app.mini.game.key == key
        return app.mini

    m = run("cricket")
    g = m.game
    for ch in "t20":
        m.on_key(ch)
    assert g.marks[0][0] == 3 and g.view()["turn"] == ["T20"]
    m.on_key("2")
    m.on_key("5")
    assert g.marks[0][6] == 1
    darts = g.darts
    m.on_key("1")
    m.on_key("0")                                           # "10" ist kein Feld -> verworfen, kein Fehlwurf
    assert g.darts == darts and "keine gültige Eingabe" in m.msg_var.get()
    m.on_key("m")
    assert g.current == 1
    app.undo()
    assert g.current == 0
    # Highscore mit Zahleneingabe + F-Tasten
    m = run("highscore", {"rounds": 1})
    m.entry_var.set("100")
    m._submit_number()
    app.submit_fkey(4)                                      # F5 = 60
    assert m.game.finished and m.game.total == [100, 60]
    mu.MiniResultDialog = fixed("close")
    pump(1.3)
    assert app.mini is None
    for cls in mu.GAMES:                                    # alle Spiele bauen ihren Bildschirm auf
        run(cls.key).render()
        app.leave_minigame()


def test_frameless_dialogs():
    theme.FRAMELESS = True
    try:
        d = gd.NewGameDialog(W.root, {"last_names": ["A", "B"]})
        calls = ORDER[id(d)]
        ovr = calls.index("overrideredirect")
        geo = next(i for i, c in enumerate(calls) if c.startswith("geometry:"))
        assert ovr < geo < calls.index("wait_visibility") and "focus_force" in calls, calls
    finally:
        theme.FRAMELESS = False
    d = gd.NewGameDialog(W.root, {"last_names": ["A", "B"]})
    assert "overrideredirect" not in ORDER[id(d)]
    app = make_app()
    before = app.cfg.get("frameless_dialogs", False)
    app.toggle_frameless()
    assert theme.FRAMELESS is (not before) and app.cfg["frameless_dialogs"] is theme.FRAMELESS
    app.toggle_frameless()
    assert theme.FRAMELESS is before


def test_menubar_and_password():
    assert lock.verify_password({}, "tsvdart") and not lock.verify_password({}, "TSV-Dart-2026")
    app = make_app()
    names = [n for n, _, _ in app.menubar.items]
    assert names == ["Spiel", "Minispiele", "Turnier", "Einstellungen", "Hilfe"], names
    assert app.menubar.open_by_letter("m") and app.menubar._open == 1
    assert "tk_popup" in ORDER[id(app.menubar.items[1][2])]
    app.menubar._closed(1)
    assert app.menubar._open is None
    # Esc-Menü: ohne die einzelnen Minispiel-Einträge der Leiste
    seen = {}

    class Capture(Fixed):
        def __init__(self, master, items):
            seen["items"] = items
    dc.MainMenuDialog = Capture
    app.open_main_menu()
    labels = [i[1] for i in seen["items"]]
    assert "Minispiel wählen..." in labels and "Cricket" not in labels
    # Minispiel direkt aus der Leiste: Auswahl ist vorbelegt
    dc.MiniGameSetupDialog = fixed(None)
    app.open_minigames(preselect="cricket")
    assert app.cfg["last_minigame"] == "cricket"


def test_station():
    from station import detect_station
    assert detect_station("station3") == 3 and detect_station("Station-6") == 6 and detect_station("pi") is None
    app = make_app()
    app.cfg["station"] = 4
    app._update_station_badge()
    assert app.station_badge.cget("text") == "STATION  4"
    app.cfg["station"] = "off"
    app._update_station_badge()
    assert app.station() is None
    # Einstellung über den Dialog: Station 2 fest
    d = gd.StationDialog(W.root, {"station": "auto"}, None, "pc")
    d.bar.select("2")
    d._ok()
    assert d.result == 2
    d = gd.StationDialog(W.root, {"station": 5}, 3, "station3")
    assert d.var.get() == "5"
    d.bar.select("auto")
    d._ok()
    assert d.result == "auto"
    dc.StationDialog = fixed(6)
    app.open_station_settings()
    assert app.cfg["station"] == 6 and app.station_badge.cget("text") == "STATION  6"
    # Turnier: Stationsnummer wird im Verbindungsdialog vorgeschlagen
    seen = {}

    class Conn(Fixed):
        def __init__(self, master, cfg):
            seen["station"] = cfg.get("tournament_station")
    ui.ConnectDialog = Conn
    app.connect_station()
    assert seen["station"] == 6
    # Minispiel zeigt die Station ebenfalls
    dc.MiniGameSetupDialog = fixed({"key": "highscore", "names": ["A", "B"], "options": {}})
    app.open_minigames()
    assert app.mini.station_badge.cget("text") == "STATION  6"
    app.leave_minigame()


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok ", name)
    errors = [entry for entry in LOG if entry[0] == "showerror"]
    print("(erwartete Fehlermeldungen aus Ablehnungs-Tests:", len(errors), ")")
    print("ALLE GUI-TESTS OK")
