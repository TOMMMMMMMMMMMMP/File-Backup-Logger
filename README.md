# File Backup Logger

A desktop application that backs up folders with automatic versioning, ZIP compression, activity logging, and a simple GUI.

## Features

- Copy or ZIP compress a folder to a destination
- Automatic versioning: `backup_2026-06-25_v1`, `_v2`, `_v3`...
- Activity log with file count and duration
- Tkinter GUI with source/destination folder picker
- Config file (`config.json`) saves your last used folders and preferences
- Full error handling: missing folder, empty source, permission denied

## Architecture (MVC)

```
File-Backup-Logger/

├── main.py                        # Entry point
├── backup.py                      # Reusable helper functions
├── config.json                    # User preferences (auto-generated)
├── model/
│   ├── backup_item.py             # BackupItem dataclass
│   └── backup_engine.py           # BackupEngine — copy, zip, versioning
├── view/
│   └── app_view.py                # Tkinter GUI
├── controller/
│   └── app_controller.py          # Bridges View and Model
├── utils/
│   └── logger.py                  # AppLogger — logs/backup.log
└── tests/
└── test_backup_engine.py      # Unit tests

```

## Requirements

Python 3.10+ — standard library only, no external packages needed.

## How to run

```bash
git clone https://github.com/TOMMMMMMMMMMMMP/File-Backup-Logger.git
cd File-Backup-Logger
python main.py
```

## How to use

1. Click **Browse…** next to Source folder and select the folder to back up.
2. Click **Browse…** next to Destination folder and select where to save the backup.
3. Check **Compress as ZIP** if you want a compressed backup.
4. Click **▶ Start Backup** — the activity log shows the result in real time.
5. Run again on the same destination to get a new versioned backup automatically.

## Log file

Every backup is logged in `logs/backup.log` with timestamp, version, mode, file count, and duration.

## Running tests

```bash
python tests\test_backup_engine.py
```

## Screenshot

![App screenshot](assets/screenshot.png)
