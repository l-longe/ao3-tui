# app.py: A Textual TUI for AO3 app

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Button, Static, Input, DataTable
from textual.containers import Vertical, Horizontal

class Ao3TUI(App):
    CSS = """
    Screen {layout: vertical;}
#main { layout: horizontal; }
    #col-left, #col-mid, #col-right { height: 1fr; }
    #col-left { width: 30%; min-width: 28; }
    #col-mid  { width: 40%; min-width: 36; }
    #col-right{ width: 30%; min-width: 28; }
    DataTable { border: solid gray; }
    """
    BINDINGS = [("q", "quit", "Quit")]