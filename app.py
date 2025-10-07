# app.py: A Textual TUI for AO3 app

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Button, Static, Input, DataTable
from textual.containers import Vertical, Horizontal

class Ao3TUI(App):
    CSS = """
    Screen {
        layout: vertical;
        background: transparent;
    }

    #main {
        layout: horizontal;
    }

    #col-left, #col-mid, #col-right { 
        height: 1fr; 
    }

    #col-left {
        width: 30%; min-width: 28;
    }

    #col-mid  {
        width: 40%; min-width: 36;
    }

    #col-right {
    width: 30%; min-width: 28;
    }

    DataTable {
    border: solid gray;
    background: transparent;
    }


    """
    BINDINGS = [("q", "quit", "quit")]

    def compose(self) -> ComposeResult:
        yield Header()

        with Horizontal(id="main"):
            with Vertical(id="col-left"):
                 yield Static("bookmarks", id="lbl-bookmarks")
                 self.tbl_bookmarks = DataTable(id="tbl-bookmarks")
                 yield self.tbl_bookmarks

            with Vertical(id="col-mid"):
                 yield Static("search", id="lbl-search")
                 self.input_search = Input(placeholder="type here (not functional yet)", id="search")
                 yield self.input_search
                 self.tbl_results = DataTable(id="tbl-results")
                 yield self.tbl_results

            with Vertical(id="col-right"):
                 yield Static("Details", id="lbl-details")
                 self.details = Static("Details panel", id="details")
                 yield self.details

        yield Footer()


if __name__ == "__main__":
     Ao3TUI().run()