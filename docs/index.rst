.. include:: ../README.rst

Resources are exposed via a `referencing.Registry`.

The purpose of this package is to provide these schemas via an explicit public API.
In other words, if you're authoring schemas, or building JSON Schema tooling, or otherwise need access to the JSON Schema official metaschemas and vocabularies, they're exposed here for runtime use in a way that doesn't require you to copy them, or to reach into the data files of a Python package you didn't necessarily author.

Usage
-----

For runtime access, the main object provided is `jsonschema_specifications.REGISTRY`, which is a `referencing.Registry` (or more specifically a `referencing.jsonschema.SchemaRegistry`) containing all of the "official" JSON Schemas.

For full details on using it, see the `referencing documentation <referencing:intro>`, but for example:

.. code::

    from jsonschema_specifications import REGISTRY as SPECIFICATIONS

    DRAFT202012_DIALECT_URI = "https://json-schema.org/draft/2020-12/schema"
    print(SPECIFICATIONS.contents(DRAFT202012_DIALECT_URI))

    # -> prints the Draft 2020-12 meta-schema

Static Types
------------

If you author JSON Schemas by hand in Python,
`jsonschema_specifications.dialects` provides a submodule for each dialect
(such as `jsonschema_specifications.dialects.draft202012`)
exposing ``Schema``
(a `typing.TypedDict` describing all of the keywords in that dialect,
or a union with `bool` for dialects supporting boolean schemas).
Annotating a schema with one lets your editor offer completions for keywords, ``$schema`` URIs, ``type`` names, and ``format`` names,
and lets a type checker catch misspelled keywords, wrong-dialect keywords, and values of the wrong type:

.. testcode::

    from jsonschema_specifications.dialects import draft202012

    schema: draft202012.Schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "properties": {"name": {"type": "string"}},
        "required": ["name"],
    }

    bad: draft202012.Schema = {"required": "name"}  # flagged by your type checker

These types are purely static:
they don't validate anything at runtime,
and they cannot express constraints beyond the shape of each keyword's value.
If you only import them for static type checking and care about startup time,
guard the import with `typing.TYPE_CHECKING` so importing `jsonschema_specifications` doesn't eagerly load `jsonschema_specifications.REGISTRY`.
For actually validating that a schema is valid,
use a JSON Schema implementation such as `jsonschema <https://python-jsonschema.readthedocs.io/>`_ along with the meta-schemas provided here.


Contents
--------

.. toctree::
    :glob:
    :maxdepth: 2

    api
