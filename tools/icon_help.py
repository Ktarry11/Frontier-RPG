"""The icon helper that main.py gives to every screen, for a tool that wants a picture with the icons in it."""
from pathlib import Path


def helper():
    from icon_migration_and_ui import IconUIHelper
    from icon_system_core import IconRegistry, IconRenderer
    registry = IconRegistry(data_dir=Path("data"))
    return IconUIHelper(registry, IconRenderer(registry, cache_dir=Path("assets/icons")))
