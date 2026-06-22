# Stormy Setup And Saving

Use this reference for `/storm setup`, `/storm save`, or any request to save a report.

## Config Location

Store per-user config at:

```text
~/.stormy/config.json
```

Config shape:

```json
{
  "version": 1,
  "default_report_dir": "/absolute/path/to/report/folder",
  "default_language": "auto",
  "default_mode": "quick"
}
```

## Setup Behavior

When the user runs `/storm setup`:

1. If `~/Documents/LearningMaster/000-Inbox` exists, offer it as the default Obsidian report directory.
2. If it does not exist, ask for the desired report directory.
3. Expand `~` to an absolute path.
4. Create the directory if it does not exist, unless doing so would be risky or outside local filesystem permissions.
5. Write `~/.stormy/config.json`.
6. Report the configured path.

For this user's local machine, the preferred default is:

```text
/Users/moon/Documents/LearningMaster/000-Inbox
```

For public distribution, do not hard-code that path unless it exists. Use it only as a detected local default.

## Save Behavior

When saving:

1. Read `~/.stormy/config.json`.
2. If missing and `~/Documents/LearningMaster/000-Inbox` exists, use it and write config.
3. If missing and no default exists, ask the user to run `/storm setup` or provide a path.
4. Save Markdown only after the final report is complete.
5. Verify the file exists after writing.
6. Return the absolute saved path.

## Script

Use `scripts/stormy_config.py` when available:

```bash
python scripts/stormy_config.py show
python scripts/stormy_config.py init
python scripts/stormy_config.py set-default-dir "/path/to/reports"
```

The script is optional convenience. If a runtime cannot execute scripts, follow the behavior above manually.
