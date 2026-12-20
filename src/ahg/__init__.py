"""Arithmetic Height Geometry. Research code and bilingual theorem records."""
from importlib.resources import files
import json
import re

__version__ = '1.2.0'
__author__ = "Michael Li"
from .client import APIError, Client
from .height_pi import coefficients, pi_estimate

__all__ = ["theorem", "example", "Client", "APIError", "height_pi",
           "coefficients", "pi_estimate"] + [f"t{i:02d}" for i in range(1,11)]


def _id(number):
    if type(number) is int and 1 <= number <= 10:
        return number
    if isinstance(number, str):
        m = re.fullmatch(r"(?:AHG-)?(0?[1-9]|10)", number.strip(), re.I)
        if m:
            return int(m.group(1))
    raise ValueError("expected an integer from 1 through 10 or an ID such as AHG-03")


def theorem(number, language=None):
    """Return a fresh bilingual record or just its 'zh' or 'en' LaTeX fields."""
    i = _id(number)
    raw = files(__package__).joinpath("theorems.json").read_text(encoding="utf-8")
    record = json.loads(raw)["records"][i - 1]
    if record["id"] != f"AHG-{i:02d}":
        raise ValueError("damaged or unordered index")
    if language is None:
        return record
    if language not in ("zh", "en"):
        raise ValueError("language must be 'zh' or 'en'")
    return record[language]


def example(number):
    """Run a finite example. For custom data use the module named in the record."""
    from .examples import example as run
    return run(_id(number))
