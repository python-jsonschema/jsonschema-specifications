"""
Static types for JSON Schema draft 3.
"""

# Used at runtime by get_type_hints() to resolve string forward refs.
from collections.abc import Mapping, Sequence  # noqa: TC003
from typing import Any, Literal, TypedDict

__all__ = [
    "Format",
    "Schema",
    "Type",
]

#: The names of the JSON types recognized by ``type`` and ``disallow``.
type Type = Literal[
    "any",
    "array",
    "boolean",
    "integer",
    "null",
    "number",
    "object",
    "string",
]

#: Known ``format`` names in draft 3.
type Format = Literal[
    "color",
    "date",
    "date-time",
    "email",
    "host-name",
    "ip-address",
    "ipv6",
    "phone",
    "regex",
    "style",
    "time",
    "uri",
    "utc-millisec",
]

#: A draft 3 schema (`typing.TypedDict`).
#:
#: Draft 3 has no boolean schemas, but ``additionalItems`` and
#: ``additionalProperties`` accept a boolean in place of a schema.
Schema = TypedDict(
    "Schema",
    {
        "$ref": str,
        "$schema": Literal["http://json-schema.org/draft-03/schema#"] | str,
        "additionalItems": "bool | Schema",
        "additionalProperties": "bool | Schema",
        "default": object,
        # list[str] rather than Sequence[str] is deliberate on array-of-string
        # keywords (here and across drafts) so a bare str is rejected.
        "dependencies": "Mapping[str, str | list[str] | Schema]",
        "description": str,
        "disallow": "Type | Sequence[Type | Schema]",
        "divisibleBy": int | float,
        # list[Any] rejects bare str while still accepting list[str], etc.
        "enum": list[Any],
        "exclusiveMaximum": bool,
        "exclusiveMinimum": bool,
        "extends": "Schema | Sequence[Schema]",
        "format": Format | str,
        "id": str,
        "items": "Schema | Sequence[Schema]",
        "maxItems": int,
        "maxLength": int,
        "maximum": int | float,
        "minItems": int,
        "minLength": int,
        "minimum": int | float,
        "pattern": str,
        "patternProperties": "Mapping[str, Schema]",
        "properties": "Mapping[str, Schema]",
        "required": bool,
        "title": str,
        "type": "Type | Sequence[Type | Schema]",
        "uniqueItems": bool,
    },
    total=False,
)
