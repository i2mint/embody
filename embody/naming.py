"""Generate, validate and operate on (parametrized) fields (i.e. strings, e.g. paths).

This is ``dol.naming``, under the name it also has here. The text of a template outside
its ``{fields}`` is taken literally; the regex of a field goes in ``format_dict``.

>>> from embody.naming import StrTupleDict
>>> name = StrTupleDict("{user}/{day}.wav")
>>> name.str_to_dict("bob/monday.wav")
{'user': 'bob', 'day': 'monday'}
"""

from dol.naming import *  # noqa: F401,F403
