"""
Static types for JSON Schema draft 4.
"""

from collections.abc import Mapping, Sequence
from typing import Any, Literal, TypedDict

__all__ = [
    "Format",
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

#: Known ``format`` names in draft 4.
type Format = Literal[
    "date-time",
    "email",
    "hostname",
    "ipv4",
    "ipv6",
    "uri",
]

#: A draft 4 schema (`typing.TypedDict`).
#:
#: Draft 4 has no boolean schemas, but ``additionalItems`` and
#: ``additionalProperties`` accept a boolean in place of a schema.
Schema = TypedDict(
    "Schema",
    {
        "$ref": str,
        "$schema": Literal["http://json-schema.org/draft-04/schema#"] | str,
        "additionalItems": "bool | Schema",
        "additionalProperties": "bool | Schema",
        "allOf": "Sequence[Schema]",
        "anyOf": "Sequence[Schema]",
        "default": object,
        "definitions": "Mapping[str, Schema]",
        "dependencies": "Mapping[str, list[str] | Schema]",
        "description": str,
        "enum": list[Any],
        "exclusiveMaximum": bool,
        "exclusiveMinimum": bool,
        "format": Format | str,
        "id": str,
        "items": "Schema | Sequence[Schema]",
        "maxItems": int,
        "maxLength": int,
        "maxProperties": int,
        "maximum": int | float,
        "minItems": int,
        "minLength": int,
        "minProperties": int,
        "minimum": int | float,
        "multipleOf": int | float,
        "not": "Schema",
        "oneOf": "Sequence[Schema]",
        "pattern": str,
        "patternProperties": "Mapping[str, Schema]",
        "properties": "Mapping[str, Schema]",
        "required": list[str],
        "title": str,
        "type": Type | Sequence[Type],
        "uniqueItems": bool,
    },
    total=False,
)
