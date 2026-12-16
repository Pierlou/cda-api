from dataclasses import fields

from .null import NullObject


class PrettyPrint:
    """Base class that avoids displaying empty fields of objects (None, empty lists and dicts...)"""

    def __repr__(self) -> str:
        attributes = (
            f"{f.name}={getattr(self, f.name)!r}"
            for f in fields(self)
            if getattr(self, f.name)
            and not isinstance(getattr(self, f.name), NullObject)
        )
        return f"{type(self).__name__}({', '.join(attributes)})"
