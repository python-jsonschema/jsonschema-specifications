"""
Examples exercising the static types, checked statically by ty and executed at
runtime during the ``typing`` nox session.

Lines marked with ``# ty: ignore[...]`` are *expected* to be errors; ty is
configured to error on unused ignore comments, so it fails if any of them
stop being caught.
"""

from typing import assert_type

from referencing import Resource
from referencing.jsonschema import (
    DRAFT3,
    DRAFT4,
    DRAFT202012,
    ObjectSchema,
    Schema,
    SchemaRegistry,
)

from jsonschema_specifications import REGISTRY
from jsonschema_specifications.dialects import (
    draft3,
    draft4,
    draft6,
    draft7,
    draft201909,
    draft202012,
)

assert_type(REGISTRY, SchemaRegistry)

draft3_type: draft3.Type = "any"
draft3_format: draft3.Format = "color"
draft3_schema: draft3.Schema = {
    "$schema": "http://json-schema.org/draft-03/schema#",
    "id": "urn:example:draft3",
    "type": ["string", {"type": "any"}],
    "extends": [{"required": True}],
    "additionalItems": False,
    "additionalProperties": False,
    "divisibleBy": 2,
    "exclusiveMaximum": True,
    "dependencies": {"a": "b", "c": ["d"], "e": {"minimum": 1}},
}
draft4_schema: draft4.Schema = {
    "$schema": "http://json-schema.org/draft-04/schema#",
    "id": "http://example.com/",
    "type": ["object", "null"],
    "properties": {"a": {"$ref": "#/definitions/a"}},
    "definitions": {"a": {"exclusiveMinimum": True, "minimum": 0}},
    "additionalProperties": False,
    "items": [{"type": "string"}],
    "required": ["a"],
}
draft6_bool: draft6.Schema = True
draft6_schema: draft6.ObjectSchema = {
    "$id": "http://example.com/",
    "const": {"anything": ["goes"]},
    "exclusiveMinimum": 0,
    "propertyNames": {"pattern": "^a"},
    "contains": True,
    "examples": [1, "two"],
}
draft7_bool: draft7.Schema = False
draft7_schema: draft7.ObjectSchema = {
    "$comment": "hi",
    "if": {"type": "string"},
    "then": {"format": "date-time"},
    "else": False,
    "readOnly": True,
    "writeOnly": False,
    "format": "some-custom-format",
}
draft201909_bool: draft201909.Schema = True
draft201909_schema: draft201909.ObjectSchema = {
    "$schema": "https://json-schema.org/draft/2019-09/schema",
    "$vocabulary": {"https://json-schema.org/draft/2019-09/vocab/core": True},
    "$defs": {"a": {"$anchor": "a", "$recursiveAnchor": True}},
    "$recursiveRef": "#",
    "items": [{"type": "integer"}],
    "additionalItems": False,
    "dependentRequired": {"a": ["b"]},
    "dependentSchemas": {"a": {"minContains": 1}},
    "unevaluatedProperties": False,
}
draft202012_bool: draft202012.Schema = False
draft202012_type: draft202012.Type = "object"
draft202012_format: draft202012.Format = "uuid"
draft202012_schema: draft202012.ObjectSchema = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "urn:example:draft202012",
    "$dynamicAnchor": "meta",
    "$dynamicRef": "#meta",
    "type": draft202012_type,
    "prefixItems": [{"type": "integer"}, True],
    "items": False,
    "properties": {"a": {"type": "string", "format": draft202012_format}},
    "required": ["a"],
    "deprecated": True,
    "contentSchema": {"type": "object"},
}


# -- Composition & referencing interoperability --

name_schema: draft202012.ObjectSchema = {"type": "string"}
typed_properties: dict[str, draft202012.ObjectSchema] = {"name": name_schema}
typed_subschemas: list[draft202012.ObjectSchema] = [name_schema]
typed_choices: list[str] = ["a", "b"]
composed: draft202012.Schema = {
    "properties": typed_properties,
    "allOf": typed_subschemas,
    "enum": typed_choices,
}

as_object_schema: ObjectSchema = draft202012_schema
as_schema: Schema = composed
resource = Resource.from_contents(draft202012_schema)
registry = DRAFT202012.create_resource(draft202012_schema) @ REGISTRY
assert_type(registry, SchemaRegistry)
union_resource = DRAFT202012.create_resource(composed)
draft3_resource = DRAFT3.create_resource(draft3_schema)
draft4_resource = DRAFT4.create_resource(draft4_schema)


class ExtendedDraft202012(draft202012.ObjectSchema, total=False):
    customKeyword: int


class ExtendedDraft3(draft3.Schema, total=False):
    customKeyword: int


class ExtendedDraft4(draft4.Schema, total=False):
    customKeyword: int


extended_202012: ExtendedDraft202012 = {"type": "string", "customKeyword": 1}
extended_draft3: ExtendedDraft3 = {"type": "any", "customKeyword": 1}
extended_draft4: ExtendedDraft4 = {"type": "string", "customKeyword": 1}


# -- Things which should be errors --

bad_format_alias: draft202012.Format = "not-a-format"  # ty: ignore[invalid-assignment]
extension: draft202012.Schema = {
    "type": "string",
    "x-vendor": 1,  # ty: ignore[unknown-typed-dict-constructor-key]
}
misspelled: draft202012.Schema = {
    "tpye": "string",  # ty: ignore[unknown-typed-dict-constructor-key]
}
wrong_dialect_prefix_items: draft7.Schema = {
    "prefixItems": [],  # ty: ignore[unknown-typed-dict-constructor-key]
}
wrong_dialect_additional_items: draft202012.Schema = {
    "additionalItems": False,  # ty: ignore[unknown-typed-dict-constructor-key]
}
wrong_dialect_items_array: draft202012.Schema = {
    "items": [{"type": "string"}],  # ty: ignore[invalid-argument-type]
}
wrong_dialect_recursive_anchor_bool: draft202012.Schema = {
    "$recursiveAnchor": True,  # ty: ignore[invalid-argument-type]
}
wrong_dialect_id_in_draft6: draft6.Schema = {
    "id": "http://example.com/",  # ty: ignore[unknown-typed-dict-constructor-key]
}
wrong_dialect_dollar_id_in_draft4: draft4.Schema = {
    "$id": "http://example.com/",  # ty: ignore[unknown-typed-dict-constructor-key]
}
wrong_dialect_disallow_in_draft4: draft4.Schema = {
    "disallow": "string",  # ty: ignore[unknown-typed-dict-constructor-key]
}
bad_type: draft202012.Schema = {
    "type": "strng",  # ty: ignore[invalid-argument-type]
}
bad_value: draft202012.Schema = {
    "minLength": "1",  # ty: ignore[invalid-argument-type]
}
bad_required_202012: draft202012.Schema = {
    "required": "a",  # ty: ignore[invalid-argument-type]
}
bad_required_draft6: draft6.Schema = {
    "required": "a",  # ty: ignore[invalid-argument-type]
}
bad_required_draft3: draft3.Schema = {
    "required": ["a"],  # ty: ignore[invalid-argument-type]
}
bad_required_draft4_bool: draft4.Schema = {
    "required": True,  # ty: ignore[invalid-argument-type]
}
bad_enum: draft202012.Schema = {
    "enum": "abc",  # ty: ignore[invalid-argument-type]
}
bad_enum_draft7: draft7.Schema = {
    "enum": "abc",  # ty: ignore[invalid-argument-type]
}
bad_examples: draft202012.Schema = {
    "examples": "abc",  # ty: ignore[invalid-argument-type]
}
bad_dependent_required_201909: draft201909.Schema = {
    "dependentRequired": {"a": "b"},  # ty: ignore[invalid-argument-type]
}
bad_dependent_required: draft202012.Schema = {
    "dependentRequired": {"a": "b"},  # ty: ignore[invalid-argument-type]
}
bad_dependencies_str: draft4.Schema = {
    "dependencies": {"a": "b"},  # ty: ignore[invalid-argument-type]
}
bad_nested: draft202012.Schema = {
    "properties": {"a": {"type": 3}},  # ty: ignore[invalid-argument-type]
}
bad_bool_in_draft3_top: draft3.Schema = True  # ty: ignore[invalid-assignment]
bad_bool_in_draft4_top: draft4.Schema = True  # ty: ignore[invalid-assignment]
bad_bool_in_draft4: draft4.Schema = {
    "properties": {"a": True},  # ty: ignore[invalid-argument-type]
}
bad_bool_in_object_schema: draft202012.ObjectSchema = True  # ty: ignore[invalid-assignment]
bad_draft3_bare_type: draft3.Schema = {
    "type": {"type": "string"},  # ty: ignore[invalid-argument-type]
}
bad_draft3_bare_disallow: draft3.Schema = {
    "disallow": {"type": "string"},  # ty: ignore[invalid-argument-type]
}
draft4_exclusive: draft4.Schema = {
    "exclusiveMaximum": 5,  # ty: ignore[invalid-argument-type]
}
