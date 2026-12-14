"""
Static types for JSON Schema draft 6.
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

#: Known ``format`` names in draft 6.
type Format = Literal[
    "date-time",
    "email",
    "hostname",
    "ipv4",
    "ipv6",
    "json-pointer",
    "uri",
    "uri-reference",
    "uri-template",
]

#: A draft 6 schema, i.e. either a schema object or a boolean.
type Schema = ObjectSchema | bool

#: A draft 6 schema object (`typing.TypedDict`).
ObjectSchema = TypedDict(
    "ObjectSchema",
    {
        "$id": str,
        "$ref": str,
        "$schema": Literal["http://json-schema.org/draft-06/schema#"] | str,
        "additionalItems": Schema,
        "additionalProperties": Schema,
        "allOf": Sequence[Schema],
        "anyOf": Sequence[Schema],
        "const": object,
        "contains": Schema,
        "default": object,
        "definitions": Mapping[str, Schema],
        "dependencies": Mapping[str, list[str] | Schema],
        "description": str,
        "enum": list[Any],
        "examples": list[Any],
        "exclusiveMaximum": int | float,
        "exclusiveMinimum": int | float,
        "format": Format | str,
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
        "required": list[str],
        "title": str,
        "type": Type | Sequence[Type],
        "uniqueItems": bool,
    },
    total=False,
)
