from typer_cloup.core import TyperGroup

from factotum import *

factum = Factum()
factum.add_sub(Factum(), cls=TyperGroup)
