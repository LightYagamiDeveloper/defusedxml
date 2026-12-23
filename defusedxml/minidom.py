# defusedxml
#
# Copyright (c) 2013 by Christian Heimes <christian@python.org>
# Licensed to PSF under a Contributor Agreement.
# See https://www.python.org/psf/license for licensing details.
"""Defused xml.dom.minidom"""

from __future__ import annotations

from typing import IO, Any, cast
from xml.dom.minidom import Document, _do_pulldom_parse  # type: ignore[attr-defined]

from . import expatbuilder as _expatbuilder
from . import pulldom as _pulldom

__origin__ = "xml.dom.minidom"


def parse(
    file: str | IO[bytes],
    parser: Any = None,
    bufsize: int | None = None,
    forbid_dtd: bool = False,
    forbid_entities: bool = True,
    forbid_external: bool = True,
) -> Document:
    """Parse a file into a DOM by filename or file object."""
    if parser is None and not bufsize:
        return _expatbuilder.parse(
            file,
            forbid_dtd=forbid_dtd,
            forbid_entities=forbid_entities,
            forbid_external=forbid_external,
        )
    else:
        return cast(
            Document,
            _do_pulldom_parse(
                _pulldom.parse,
                (file,),
                {
                    "parser": parser,
                    "bufsize": bufsize,
                    "forbid_dtd": forbid_dtd,
                    "forbid_entities": forbid_entities,
                    "forbid_external": forbid_external,
                },
            ),
        )


def parseString(
    string: str | bytes,
    parser: Any = None,
    forbid_dtd: bool = False,
    forbid_entities: bool = True,
    forbid_external: bool = True,
) -> Document:
    """Parse a file into a DOM from a string."""
    if parser is None:
        return _expatbuilder.parseString(
            string,
            forbid_dtd=forbid_dtd,
            forbid_entities=forbid_entities,
            forbid_external=forbid_external,
        )
    else:
        return cast(
            Document,
            _do_pulldom_parse(
                _pulldom.parseString,
                (string,),
                {
                    "parser": parser,
                    "forbid_dtd": forbid_dtd,
                    "forbid_entities": forbid_entities,
                    "forbid_external": forbid_external,
                },
            ),
        )
