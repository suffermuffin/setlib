from typing  import TYPE_CHECKING
from logging import Formatter

from .config import Fmts


if TYPE_CHECKING:
    default : Formatter
    simple  : Formatter
    rich    : Formatter
    minimal : Formatter


def __getattr__(name : Fmts) -> Formatter:
    
    match name:
        case "default":
            return Formatter()
        
        case "minimal":
            return Formatter(
                fmt="%(asctime)s : %(levelname)s : %(name)s : %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
            )
        
        case "simple":
            return Formatter(
                fmt="%(asctime)s | %(levelname)-8s | %(name)-25s | %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
            )
        
        case "rich":
            return Formatter(
                fmt="%(asctime)s | \033[1m%(levelname)-8s\033[0m | \033[36m%(name)-25s\033[0m | %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
            )
        
        case _:
            raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


