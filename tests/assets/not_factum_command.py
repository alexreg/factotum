from typer_cloup.core import TyperCommand

from factotum import *

factum = Factum()


@factum.command(cls=TyperCommand)
def command():  # pragma: no cover
    pass
