from typing import Literal

import typer
from rich.console import Console
from rich.table import Table

from distill import config, hw, models

app = typer.Typer(no_args_is_help=True, help="Show or switch the small local model.")
out = Console()
Prec = Literal["4bit", "8bit"] | None


def table(mem_gb: float, prec: str, show_key: bool = False) -> Table:
    t = Table(box=None)
    cols = ["Model", f"Size ({prec})", "Fits?", "Good for"]
    if show_key:
        cols.insert(1, "Key")
    else:
        cols.insert(0, "")
    for col in cols:
        t.add_column(col)
    for i, m in enumerate(models.CATALOG, 1):
        ok = "yes" if models.fits(m, prec, mem_gb) else "no"
        row = [m.name, f"~{m.sizes[prec]} GB", ok, m.note]
        if show_key:
            row.insert(1, m.key)
        else:
            row.insert(0, f"{i})")
        t.add_row(*row)
    custom = ["Custom", "", "", "any Hugging Face model"]
    if show_key:
        custom.insert(1, "")
    else:
        custom.insert(0, f"{len(models.CATALOG) + 1})")
    t.add_row(*custom)
    return t


@app.command("list")
def ls(precision: Prec = typer.Option(None, help="Default: from config")) -> None:
    """Show models and whether they fit this machine."""
    prec = precision
    if prec is None:
        try:
            prec = config.load().precision
        except config.MissingConfigError:
            prec = "4bit"
    out.print(table(hw.detect().mem_gb, prec, show_key=True))


@app.command("set")
def set_(key: str, precision: Prec = typer.Option(None)) -> None:
    """Switch the small local model. Takes a catalog key or a Hugging Face repo id."""
    cfg = config.load()
    cfg.precision = precision or cfg.precision
    try:
        models.repo(key, cfg.precision, hw.detect().mem_gb, cfg.engine)
    except (KeyError, ValueError) as e:
        out.print(f"[red]{e}[/red]")
        raise typer.Exit(2) from None
    cfg.model = key
    config.save(cfg)
    out.print(f"model set to {key} ({cfg.precision}). Captured data will be retrained on the next run.")
