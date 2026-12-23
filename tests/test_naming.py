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


# ------------------------------------------------ parsing, on a template of six fields

TEMPLATE = "shelf-{shop}/loaves/kept/{baker}/{oven}/{day}/{start}_{end}"
FIELDS = ("shop", "baker", "oven", "day", "start", "end")
KEY = "shelf-north/loaves/kept/ada/stone/2031-04-01/600_645"
PARSED = {
    "shop": "north",
    "baker": "ada",
    "oven": "stone",
    "day": "2031-04-01",
    "start": 600,
    "end": 645,
}


def _times_as_numbers(**info):
    return {k: int(v) if k in ("start", "end") else v for k, v in info.items()}


@pytest.fixture(
    params=[_times_as_numbers, {"start": int, "end": int}], ids=["function", "dict"]
)
def loaves(request):
    return embody.naming.StrTupleDictWithPrefix(
        TEMPLATE,
        format_dict={"start": r"\d+", "end": r"\d+"},
        process_info_dict=request.param,
        sep="/",
    )


def test_every_field_of_a_long_template_is_returned_and_processed(loaves):
    assert tuple(loaves.fields) == FIELDS
    for parse in (loaves.info_dict, loaves.str_to_dict):
        assert parse(KEY) == PARSED
        assert list(parse(KEY)) == list(FIELDS)
        assert {type(parse(KEY)[k]) for k in ("start", "end")} == {int}


def test_without_a_process_the_fields_are_strings():
    name = embody.naming.StrTupleDict(TEMPLATE, sep="/")
    assert name.info_dict(KEY) == {**PARSED, "start": "600", "end": "645"}


@pytest.mark.parametrize("field", ["shop", "baker", "oven", "day"])
def test_extract_gives_one_field(loaves, field):
    assert loaves.extract(field, KEY) == PARSED[field]


def test_extract_gives_a_field_as_it_is_written(loaves):
    assert (loaves.extract("start", KEY), loaves.extract("end", KEY)) == ("600", "645")


@pytest.mark.parametrize(
    "prefix",
    [
        "shelf-",
        "shelf-north/loaves/kept/",
        "shelf-north/loaves/kept/ada/",
        "shelf-north/loaves/kept/ada/stone/",
        "shelf-north/loaves/kept/ada/stone/2031-04-01/",
        "shelf-north/loaves/kept/ada/stone/2031-04-01/600_",
        KEY,
    ],
)
def test_a_prefix_up_to_any_field_is_valid(loaves, prefix):
    assert loaves.is_valid_prefix(prefix)


@pytest.mark.parametrize(
    "prefix",
    [
        "shelf",
        "shelf-north",
        "shelf-north/loaves/",  # inside the literal text between two fields
        "shelf-north/loaves/kept",
        "shelf-north/loaves/kept/ada",
        "shelf-north/loaves/kept/ada/stone/2031-04-01/600",
        "shelf-north/loaves/kept/ada/stone/2031-04-01/early_",
        KEY + "/",
    ],
)
def test_a_prefix_that_stops_elsewhere_is_not_valid(loaves, prefix):
    assert not loaves.is_valid_prefix(prefix)


def test_a_field_stops_at_the_separator_unless_its_pattern_says_otherwise():
    slash = embody.naming.StrTupleDict("{shop}/kept/{loaf}", sep="/")
    assert slash.is_valid("north/kept/rye") and slash.is_valid(r"north/kept/rye\dark")
    assert not slash.is_valid("north/kept/rye/dark")
    assert not slash.is_valid("north/west/kept/rye")
    assert not slash.is_valid("north/kept/")
    comma = embody.naming.StrTupleDict("{shop},{loaf}", sep=",")
    assert comma.str_to_dict("north/west,rye") == {"shop": "north/west", "loaf": "rye"}
    assert not comma.is_valid("north,west,rye")
    backslash = embody.naming.StrTupleDict("{shop}/kept/{loaf}", sep="\\")
    assert backslash.is_valid("north/kept/rye/dark")
    assert not backslash.is_valid("north/kept/rye\\dark")
    anything = embody.naming.StrTupleDict(
        "{shop}/kept/{loaf}", format_dict={"loaf": ".+"}, sep="/"
    )
    assert anything.info_dict("north/kept/rye/dark")["loaf"] == "rye/dark"


# ------------------------------------------------ the example schemes that the module ships

EVENT = (
    "s3://bucket-north/example/files/ada/stone/2031-04-01/1932800000000_1932800060000"
)


def test_the_example_scheme_of_events():
    name = embody.naming.BigDocTest.mk_e_naming()
    assert name.is_valid(EVENT)
    assert not name.is_valid(
        "s3://uploads/north/upload/files/ada/2031-04-01/stone/rye.wav"
    )
    assert name.info_dict(EVENT) == {
        "group": "north",
        "user": "ada",
        "subuser": "stone",
        "day": "2031-04-01",
        "s_ums": 1932800000000,
        "e_ums": 1932800060000,
    }
    assert (name.extract("group", EVENT), name.extract("user", EVENT)) == (
        "north",
        "ada",
    )


@pytest.mark.parametrize(
    "prefix, valid",
    [
        ("s3://bucket-", True),
        ("s3://bucket-north", False),
        ("s3://bucket-north/example/", False),
        ("s3://bucket-north/example/files", False),
        ("s3://bucket-north/example/files/", True),
        ("s3://bucket-north/example/files/ada/stone/2031-04-01/", True),
        ("s3://bucket-north/example/files/ada/stone/2031-04-01/0_0", True),
        ("s3://bucket-north/example/files/ada/stone/2031-04-01/0-0", False),
    ],
)
def test_the_prefixes_of_the_example_scheme_of_events(prefix, valid):
    assert embody.naming.BigDocTest.mk_e_naming().is_valid_prefix(prefix) is valid


def test_the_example_scheme_of_uploads():
    name = embody.naming.BigDocTest.mk_u_naming()
    key = "s3://uploads/north/upload/files/ada/2031-04-01/stone/rye.wav"
    assert name.info_dict(key) == {
        "group": "north",
        "user": "ada",
        "day": "2031-04-01",
        "subuser": "stone",
        "filename": "rye.wav",
    }
    assert (name.extract("group", key), name.extract("user", key)) == ("north", "ada")
