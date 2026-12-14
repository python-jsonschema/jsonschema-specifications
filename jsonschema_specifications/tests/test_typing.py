"""
Ensure the static dialect types track the shipped meta-schemas.
"""

from collections.abc import Mapping
from typing import Literal, get_args, get_origin, get_type_hints

import pytest

from jsonschema_specifications import REGISTRY
from jsonschema_specifications.dialects import (
    draft3,
    draft4,
    draft6,
    draft7,
    draft201909,
    draft202012,
)

#: Keywords which each dialect supports but whose meta-schema doesn't
#: happen to list.
UNLISTED = {
    "http://json-schema.org/draft-04/schema#": {"$ref"},
    "http://json-schema.org/draft-07/schema#": {"writeOnly"},
}

DIALECTS = [
    ("http://json-schema.org/draft-03/schema#", draft3),
    ("http://json-schema.org/draft-04/schema#", draft4),
    ("http://json-schema.org/draft-06/schema#", draft6),
    ("http://json-schema.org/draft-07/schema#", draft7),
    ("https://json-schema.org/draft/2019-09/schema", draft201909),
    ("https://json-schema.org/draft/2020-12/schema", draft202012),
]

OBJECT_SCHEMAS = [
    ("http://json-schema.org/draft-03/schema#", draft3.Schema),
    ("http://json-schema.org/draft-04/schema#", draft4.Schema),
    ("http://json-schema.org/draft-06/schema#", draft6.ObjectSchema),
    ("http://json-schema.org/draft-07/schema#", draft7.ObjectSchema),
    ("https://json-schema.org/draft/2019-09/schema", draft201909.ObjectSchema),
    ("https://json-schema.org/draft/2020-12/schema", draft202012.ObjectSchema),
]

IMPORTED_TYPING_NAMES = {"Any", "Literal", "Mapping", "Sequence", "TypedDict"}


def keywords(uri):
    """
    All keywords known to the given dialect's meta-schema and vocabularies.
    """
    metaschema = REGISTRY.contents(uri)
    assert isinstance(metaschema, Mapping)
    known = set(metaschema.get("properties", {}))
    resolver = REGISTRY.resolver(uri)
    for subschema in metaschema.get("allOf", ()):
        vocabulary = resolver.lookup(subschema["$ref"]).contents
        assert isinstance(vocabulary, Mapping)
        known.update(vocabulary.get("properties", {}))
    return known | UNLISTED.get(uri, set())


def test_all_shipped_dialects_have_modules():
    metaschemas = {uri for uri in REGISTRY if "/meta/" not in uri}
    assert {uri.rstrip("#") for uri, _ in DIALECTS} == metaschemas


@pytest.mark.parametrize("uri, Schema", OBJECT_SCHEMAS)
def test_keywords_match_metaschema(uri, Schema):
    assert set(Schema.__annotations__) == keywords(uri)


@pytest.mark.parametrize("uri, Schema", OBJECT_SCHEMAS)
def test_type_hints_resolve_and_non_total(uri, Schema):
    assert set(get_type_hints(Schema)) == keywords(uri)
    assert Schema.__total__ is False


@pytest.mark.parametrize("uri, Schema", OBJECT_SCHEMAS)
def test_schema_uri_literal_matches_metaschema(uri, Schema):
    schema_hint = get_type_hints(Schema)["$schema"]
    literal_arms = [
        arg for arg in get_args(schema_hint) if get_origin(arg) is Literal
    ]
    assert len(literal_arms) == 1
    assert get_args(literal_arms[0]) == (uri,)


@pytest.mark.parametrize(
    "dialect",
    [draft6, draft7, draft201909, draft202012],
)
def test_boolean_schema_aliases_resolve(dialect):
    assert dialect.Schema.__value__ == (dialect.ObjectSchema | bool)


@pytest.mark.parametrize(
    "uri, dialect",
    [
        ("http://json-schema.org/draft-04/schema#", draft4),
        ("http://json-schema.org/draft-06/schema#", draft6),
        ("http://json-schema.org/draft-07/schema#", draft7),
        ("https://json-schema.org/draft/2019-09/meta/validation", draft201909),
        ("https://json-schema.org/draft/2020-12/meta/validation", draft202012),
    ],
)
def test_types_match_metaschema(uri, dialect):
    schema = REGISTRY.contents(uri)
    assert isinstance(schema, Mapping)
    defs = schema.get("$defs") or schema["definitions"]
    assert set(get_args(dialect.Type.__value__)) == set(
        defs["simpleTypes"]["enum"],
    )


def test_draft3_types():
    assert set(get_args(draft3.Type.__value__)) == set(
        get_args(draft4.Type.__value__),
    ) | {"any"}


@pytest.mark.parametrize("dialect", [dialect for _, dialect in DIALECTS])
def test_formats_are_nonempty_strings(dialect):
    formats = get_args(dialect.Format.__value__)
    assert formats
    assert all(isinstance(each, str) for each in formats)


@pytest.mark.parametrize("dialect", [dialect for _, dialect in DIALECTS])
def test_public_exports(dialect):
    defined = {
        name
        for name in vars(dialect)
        if not name.startswith("_") and name not in IMPORTED_TYPING_NAMES
    }
    assert set(dialect.__all__) == defined
