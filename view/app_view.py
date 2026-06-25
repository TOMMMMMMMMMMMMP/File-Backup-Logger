import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from datetime import datetime
from backup import format_duration


class AppView(tk.Tk):
    """All tkinter UI lives here."""

    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.title("File Backup Logger")
        self.geometry("640x500")
        self.resizable(False, False)
        self._build_ui()
        self._load_saved_config()

    def _build_ui(self) -> None:
        self.configure(padx=20, pady=20)

        # Source row
        ttk.Label(self, text="Source folder").pack(anchor="w")
        src_frame = ttk.Frame(self)
        src_frame.pack(fill="x", pady=(4, 12))
        self.src_var = tk.StringVar()
        ttk.Entry(src_frame, textvariable=self.src_var,
                  state="readonly").pack(side="left", fill="x", expand=True)
        ttk.Button(src_frame, text="Browse…",
                   command=self._on_browse_source).pack(side="right", padx=(8, 0))

        # Destination row
        ttk.Label(self, text="Destination folder").pack(anchor="w")
        dest_frame = ttk.Frame(self)
        dest_frame.pack(fill="x", pady=(4, 12))
        self.dest_var = tk.StringVar()
        ttk.Entry(dest_frame, textvariable=self.dest_var,
                  state="readonly").pack(side="left", fill="x", expand=True)
        ttk.Button(dest_frame, text="Browse…",
                   command=self._on_browse_dest).pack(side="right", padx=(8, 0))

        # Options row
        options_frame = ttk.Frame(self)
        options_frame.pack(fill="x", pady=(0, 12))
        self.zip_var = tk.BooleanVar(value=self.controller.get_zipped())
        ttk.Checkbutton(options_frame, text="Compress as ZIP",
                        variable=self.zip_var,
                        command=self._on_zip_toggle).pack(side="left")

        # Backup button
        self.btn_backup = ttk.Button(self, text="▶  Start Backup",
                                     command=self._on_backup, state="disabled")
        self.btn_backup.pack(fill="x", pady=(0, 12))

        # Log area
        ttk.Label(self, text="Activity log").pack(anchor="w")
        self.log_box = tk.Text(self, height=14, state="disabled",
                               relief="flat", background="#f5f5f5",
                               font=("Courier", 10))
        self.log_box.pack(fill="both", expand=True)

    def _load_saved_config(self) -> None:
        """Pre-fill fields from saved config."""
        src = self.controller.get_source()
        dest = self.controller.get_destination()
        if src:
            self.src_var.set(src)
        if dest:
            self.dest_var.set(dest)
        self.zip_var.set(self.controller.get_zipped())
        self._update_backup_button()

    def _on_browse_source(self) -> None:
        folder = filedialog.askdirectory(title="Select source folder")
        if folder:
            self.src_var.set(folder)
            self.controller.set_source(folder)
            self._append_log(f"Source: {folder}")
            self._update_backup_button()

    def _on_browse_dest(self) -> None:
        folder = filedialog.askdirectory(title="Select destination folder")
        if folder:
            self.dest_var.set(folder)
            self.controller.set_destination(folder)
            self._append_log(f"Destination: {folder}")
            self._update_backup_button()

    def _on_zip_toggle(self) -> None:
        self.controller.set_zipped(self.zip_var.get())

    def _on_backup(self) -> None:
        self._append_log("Starting backup...")
        item, error = self.controller.run_backup()

        if error:
            messagebox.showerror("Backup Error", error)
            self._append_log(f"Error: {error}")
            return

        mode = "ZIP" if item.zipped else "COPY"
        self._append_log(f"--- Backup complete ---")
        self._append_log(f"Mode     : {mode}")
        self._append_log(f"Version  : v{item.version}")
        self._append_log(f"Files    : {item.file_count}")
        self._append_log(f"Duration : {format_duration(item.duration)}")
        self._append_log(f"Dest     : {item.destination}")
        self._append_log(f"Status   : {item.status.upper()}")

    def _update_backup_button(self) -> None:
        has_src = bool(self.src_var.get())
        has_dest = bool(self.dest_var.get())
        self.btn_backup.config(
            state="normal" if has_src and has_dest else "disabled"
        )

    def _append_log(self, message: str) -> None:
        ts = datetime.now().strftime("%H:%M:%S")
        self.log_box.config(state="normal")
        self.log_box.insert("end", f"[{ts}] {message}\n")
        self.log_box.see("end")
        self.log_box.config(state="disabled")
