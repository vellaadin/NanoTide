from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from nanotide.tidal_client import TidalClient


class MainWindow(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("NanoTide")
        self.geometry("1100x700")

        self.client = TidalClient()

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        main = ttk.Frame(self, padding=12)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="NanoTide — Tidal to iPod exporter", font=("Segoe UI", 15, "bold")).pack(anchor="w", pady=(0, 12))

        login_frame = ttk.LabelFrame(main, text="Tidal account", padding=12)
        login_frame.pack(fill="x", pady=(0, 12))

        ttk.Label(login_frame, text="Login via browser").grid(row=0, column=0, sticky="w", padx=(0, 8), pady=4)
        self.login_button = ttk.Button(login_frame, text="Connect to Tidal", command=self.connect_to_tidal)
        self.login_button.grid(row=0, column=1, sticky="w", pady=4)

        self.status_var = tk.StringVar(value="Ready")
        ttk.Label(login_frame, textvariable=self.status_var).grid(row=1, column=0, columnspan=2, sticky="w", pady=(8, 0))
        login_frame.columnconfigure(1, weight=1)

        browse_frame = ttk.LabelFrame(main, text="Library", padding=12)
        browse_frame.pack(fill="both", expand=True)

        left = ttk.Frame(browse_frame)
        left.pack(side="left", fill="both", expand=True, padx=(0, 8))
        right = ttk.Frame(browse_frame)
        right.pack(side="right", fill="both", expand=True)

        self.library_tree = ttk.Treeview(left, columns=("type",), show="tree headings")
        self.library_tree.heading("#0", text="Library")
        self.library_tree.heading("type", text="Type")
        self.library_tree.column("#0", width=260, stretch=True)
        self.library_tree.column("type", width=120, stretch=False)
        self.library_tree.pack(fill="both", expand=True)

        self.library_tree.insert("", "end", text="My Library", values=("Root",))
        self.library_tree.insert("", "end", text="Albums", values=("Folder",))
        self.library_tree.insert("", "end", text="Playlists", values=("Folder",))
        self.library_tree.insert("", "end", text="Tracks", values=("Folder",))

        self.track_list = tk.Listbox(right, height=12, selectmode="extended")
        self.track_list.pack(fill="both", expand=True)

        action_frame = ttk.Frame(main)
        action_frame.pack(fill="x", pady=(12, 0))
        ttk.Button(action_frame, text="Add to queue").pack(side="left", padx=(0, 8))
        ttk.Button(action_frame, text="Download selected").pack(side="left", padx=(0, 8))
        ttk.Button(action_frame, text="Export to iPod").pack(side="left")

        self.queue_box = tk.Listbox(main, height=8)
        self.queue_box.pack(fill="both", expand=True, pady=(12, 8))

    def connect_to_tidal(self) -> None:
        try:
            connected = self.client.login_oauth(print)
            if connected:
                self.status_var.set("Connected to Tidal")
                self._populate_demo_tracks()
            else:
                self.status_var.set("Login failed or timed out")
        except Exception as exc:  # pragma: no cover - UI surface
            self.status_var.set(f"Login error: {exc}")

    def _populate_demo_tracks(self) -> None:
        self.track_list.delete(0, "end")
        for song in ["Song A", "Song B", "Song C", "Song D"]:
            self.track_list.insert("end", song)


def main() -> None:
    window = MainWindow()
    window.mainloop()


if __name__ == "__main__":
    main()
