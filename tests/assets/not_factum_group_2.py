from typer_cloup.core import TyperGroup

from factotum import *

factum = Factum()


@factum.callback(cls=TyperGroup)
def callback():  # pragma: no cover
    pass
