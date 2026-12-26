from typing import Any

import typer_cloup as typer

from factotum import *

factum = Factum()


class CustomContext(typer.Context):
    pass


class CustomCommand(Command):
    context_class: Any = CustomContext
