from pathlib import Path


# Keep the judged line deterministic, local, and within the published cap.
ENTRY = "Spreadsheet — named because she walked across my keyboard, deleted my budget, and somehow improved it."

Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
