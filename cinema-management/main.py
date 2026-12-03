
from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Button, Static, DataTable
from textual.containers import Horizontal, Vertical


class CinemaApp(App):

    TITLE = "Cinema Management System"
    SUB_TITLE = "Cinema Administration Panel"

    CSS = """
    Screen {
        background: #101827;
    }

    #sidebar {
        width: 25;
        background: #1e293b;
        padding: 1;
        border-right: solid #334155;
    }

    #sidebar-title {
        color: #38bdf8;
        text-align: center;
        text-style: bold;
        padding: 1;
    }

    #content {
        width: 1fr;
        padding: 2;
    }

    #page-title {
        color: #38bdf8;
        text-style: bold;
        padding-bottom: 1;
    }

    Button {
        width: 100%;
        margin-bottom: 1;
    }

    DataTable {
        height: 1fr;
        margin-top: 1;
    }

    #info {
        color: #94a3b8;
        padding: 1;
    }
    """

    def __init__(self):
        super().__init__()

        self.movies = []
        self.halls = []
        self.sessions = []
        self.bookings = []

    def compose(self) -> ComposeResult:

        yield Header()

        with Horizontal():

            with Vertical(id="sidebar"):
                yield Static("🎬 CINEMA", id="sidebar-title")

                yield Button("🏠 Dashboard", id="dashboard")
                yield Button("🎥 Movies", id="movies")
                yield Button("🏢 Halls", id="halls")
                yield Button("📅 Sessions", id="sessions")
                yield Button("🎟 Bookings", id="bookings")
                yield Button("❌ Exit", id="exit")

            with Vertical(id="content"):
                yield Static(
                    "Welcome to Cinema Management System!",
                    id="page-title"
                )

                yield Static(
                    "Choose a section from the left menu.",
                    id="info"
                )

                yield DataTable(id="table")

        yield Footer()

    def on_mount(self):
        self.show_dashboard()

    def show_dashboard(self):

        table = self.query_one("#table", DataTable)
        table.clear(columns=True)

        self.query_one("#page-title", Static).update(
            "🏠 DASHBOARD"
        )

        self.query_one("#info", Static).update(
            "Welcome! Manage your cinema using the menu."
        )

        table.add_columns("Section", "Total")

        table.add_row("Movies", str(len(self.movies)))
        table.add_row("Halls", str(len(self.halls)))
        table.add_row("Sessions", str(len(self.sessions)))
        table.add_row("Bookings", str(len(self.bookings)))

    def show_table(self, title, info, items):

        table = self.query_one("#table", DataTable)
        table.clear(columns=True)

        self.query_one("#page-title", Static).update(title)

        self.query_one("#info", Static).update(info)

        table.add_columns("No.", "Information")

        if not items:
            table.add_row("-", "No data available")
            return

        for index, item in enumerate(items, start=1):
            table.add_row(str(index), str(item))

    def on_button_pressed(self, event: Button.Pressed):

        button_id = event.button.id

        if button_id == "dashboard":
            self.show_dashboard()

        elif button_id == "movies":
            self.show_table(
                "🎥 MOVIES",
                "List of all movies",
                self.movies
            )

        elif button_id == "halls":
            self.show_table(
                "🏢 HALLS",
                "List of all cinema halls",
                self.halls
            )

        elif button_id == "sessions":
            self.show_table(
                "📅 SESSIONS",
                "Cinema schedule",
                self.sessions
            )

        elif button_id == "bookings":
            self.show_table(
                "🎟 BOOKINGS",
                "All bookings",
                self.bookings
            )

        elif button_id == "exit":
            self.exit()


if __name__ == "__main__":
    CinemaApp().run()
