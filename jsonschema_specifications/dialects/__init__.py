r"""
Static types describing the keywords of each JSON Schema dialect.

Each dialect submodule (`draft3`, `draft4`, `draft6`, `draft7`, `draft201909`,
`draft202012`) provides types whose keys and values match what that dialect's
meta-schema knows about,
as precisely as Python's type system allows.
Annotating a schema you author by hand lets a type checker catch misspelled
keywords, wrong-dialect keywords, and wrongly-typed values,
and lets an editor offer completion for keywords, ``$schema`` URIs,
``type`` names, and ``format`` names.

In each dialect:

* ``Schema`` represents any valid schema in that dialect.
  For draft 6 and later, that includes boolean schemas
  (``ObjectSchema | bool``);
  for drafts 3 and 4, which have no boolean schemas,
  ``Schema`` is itself the `typing.TypedDict`.
* ``ObjectSchema`` (for draft 6 and later) is the `typing.TypedDict`
  describing a schema *object*,
  useful when you specifically have a mapping,
  want to subclass it for top-level custom keywords,
  or want sharper key-level diagnostics on dict literals
  in type checkers like pyright and mypy.
* ``Type`` and ``Format`` describe the dialect's known JSON type names
  and format names.

.. testcode::

    from jsonschema_specifications.dialects import draft202012

    schema: draft202012.Schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "properties": {"name": {"type": "string"}},
        "required": ["name"],
    }

Note that these are `typing.TypedDict`\ s, and so are purely static:
they have no effect at runtime and do not validate anything.
Constraints beyond each keyword's static type are not enforced
(for instance, that ``minLength`` be non-negative,
or that numeric keywords reject booleans,
since `bool` subclasses `int` in Python).
If you only need these types for static checking and care about startup time,
import them under `typing.TYPE_CHECKING` to avoid eagerly loading
`jsonschema_specifications.REGISTRY`.

Because these are standard `typing.TypedDict`\ s,
unknown keywords are flagged by type checkers.
While drafts through 2020-12 permit unknown keywords
as annotations or extensions,
flagging them catches misspelled and wrong-dialect keywords.
For custom top-level keywords that are valid Python identifiers,
you can subclass ``ObjectSchema`` (or ``Schema`` on drafts 3 and 4);
for hyphenated keywords (like ``x-*``) or extensions inside nested subschemas,
suppress the check inline or type the schema as
`referencing.jsonschema.ObjectSchema`.
"""
