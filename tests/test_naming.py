"""``embody.naming`` is ``dol.naming``."""

import dol.naming
import pytest

import embody.naming


@pytest.mark.parametrize(
    "name",
    [
        "StrTupleDict",
        "StrTupleDictWithPrefix",
        "BigDocTest",
        "PartialFormatter",
        "get_fields_from_template",
        "mk_pattern_from_template_and_format_dict",
        "mk_store_from_path_format_store_cls",
        "template_to_pattern",
        "validate_kwargs",
    ],
)
def test_same_objects(name):
    assert getattr(embody.naming, name) is getattr(dol.naming, name)


def test_the_literal_text_of_a_template_is_literal():
    name = embody.naming.StrTupleDict("{user}/{day}.wav")
    assert name.is_valid("bob/monday.wav")
    assert not name.is_valid("bob/monday_wav")
