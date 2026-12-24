# mypy does not recognize the imports from `python-sql` correctly. Therefore, we gather them in this file so they can be imported from here in other places without using `type: ignore` everytime.
from sql import Column, Table  # type: ignore[attr-defined] # noqa:F401
