from pathlib import Path

# Late-for-work excuse.

Path("/output/entry.txt").write_text(
    "Sorry I'm late — the bakery queue formed a union and elected me spokesperson.",
    encoding="utf-8",
)
