"""
Static types for JSON Schema draft 7.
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

#: Known ``format`` names in draft 7.
type Format = Literal[
    "date",
    "date-time",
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
]

#: A draft 7 schema, i.e. either a schema object or a boolean.
type Schema = ObjectSchema | bool

#: A draft 7 schema object (`typing.TypedDict`).
ObjectSchema = TypedDict(
    "ObjectSchema",
    {
        "$comment": str,
        "$id": str,
        "$ref": str,
        "$schema": Literal["http://json-schema.org/draft-07/schema#"] | str,
        "additionalItems": Schema,
        "additionalProperties": Schema,
        "allOf": Sequence[Schema],
        "anyOf": Sequence[Schema],
        "const": object,
        "contains": Schema,
        "contentEncoding": str,
        "contentMediaType": str,
        "default": object,
        "definitions": Mapping[str, Schema],
        "dependencies": Mapping[str, list[str] | Schema],
        "description": str,
        "else": Schema,
        "enum": list[Any],
        "examples": list[Any],
        "exclusiveMaximum": int | float,
        "exclusiveMinimum": int | float,
        "format": Format | str,
        "if": Schema,
        "items": Schema | Sequence[Schema],
        "maxItems": int,
        "maxLength": int,
        "maxProperties": int,
        "maximum": int | float,
        "minItems": int,
        "minLength": int,
        "minProperties": int,
        "minimum": int | float,
        "multipleOf": int | float,
        "not": Schema,
        "oneOf": Sequence[Schema],
        "pattern": str,
        "patternProperties": Mapping[str, Schema],
        "properties": Mapping[str, Schema],
        "propertyNames": Schema,
        "readOnly": bool,
        "required": list[str],
        "then": Schema,
        "title": str,
        "type": Type | Sequence[Type],
        "uniqueItems": bool,
        "writeOnly": bool,
    },
    total=False,
)
