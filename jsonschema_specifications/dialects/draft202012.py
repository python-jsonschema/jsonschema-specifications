"""
Static types for JSON Schema draft 2020-12.
"""

from collections.abc import Mapping, Sequence
from typing import Any, Literal, TypedDict

__all__ = [
    "Format",
    "ObjectSchema",
    "Schema",
    "Type",
]

#: The names of the JSON types recognized by ``type``.
type Type = Literal[
    "array",
    "boolean",
    "integer",
    "null",
    "number",
    "object",
    "string",
]

#: Known ``format`` names in draft 2020-12.
type Format = Literal[
    "date",
    "date-time",
    "duration",
    "email",
    "hostname",
    "idn-email",
    "idn-hostname",
    "ipv4",
    "ipv6",
    "iri",
    "iri-reference",
    "json-pointer",
    "regex",
    "relative-json-pointer",
    "time",
    "uri",
    "uri-reference",
    "uri-template",
    "uuid",
]

#: A draft 2020-12 schema, i.e. either a schema object or a boolean.
type Schema = ObjectSchema | bool

#: A draft 2020-12 schema object (`typing.TypedDict`).
ObjectSchema = TypedDict(
    "ObjectSchema",
    {
        "$anchor": str,
        "$comment": str,
        "$defs": Mapping[str, Schema],
        "$dynamicAnchor": str,
        "$dynamicRef": str,
        "$id": str,
        # Deprecated in 2020-12; the official meta-schema defines it via
        # anchorString (str) rather than draft 2019-09's boolean.
        "$recursiveAnchor": str,
        "$recursiveRef": str,
        "$ref": str,
        "$schema": Literal["https://json-schema.org/draft/2020-12/schema"]
        | str,
        "$vocabulary": Mapping[str, bool],
        "additionalProperties": Schema,
        "allOf": Sequence[Schema],
        "anyOf": Sequence[Schema],
        "const": object,
        "contains": Schema,
        "contentEncoding": str,
        "contentMediaType": str,
        "contentSchema": Schema,
        "default": object,
        "definitions": Mapping[str, Schema],
        "dependencies": Mapping[str, list[str] | Schema],
        "dependentRequired": Mapping[str, list[str]],
        "dependentSchemas": Mapping[str, Schema],
        "deprecated": bool,
        "description": str,
        "else": Schema,
        "enum": list[Any],
        "examples": list[Any],
        "exclusiveMaximum": int | float,
        "exclusiveMinimum": int | float,
        "format": Format | str,
        "if": Schema,
        "items": Schema,
        "maxContains": int,
        "maxItems": int,
        "maxLength": int,
        "maxProperties": int,
        "maximum": int | float,
        "minContains": int,
        "minItems": int,
        "minLength": int,
        "minProperties": int,
        "minimum": int | float,
        "multipleOf": int | float,
        "not": Schema,
        "oneOf": Sequence[Schema],
        "pattern": str,
        "patternProperties": Mapping[str, Schema],
        "prefixItems": Sequence[Schema],
        "properties": Mapping[str, Schema],
        "propertyNames": Schema,
        "readOnly": bool,
        "required": list[str],
        "then": Schema,
        "title": str,
        "type": Type | Sequence[Type],
        "unevaluatedItems": Schema,
        "unevaluatedProperties": Schema,
        "uniqueItems": bool,
        "writeOnly": bool,
    },
    total=False,
)
