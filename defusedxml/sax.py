# defusedxml
#
# Copyright (c) 2013 by Christian Heimes <christian@python.org>
# Licensed to PSF under a Contributor Agreement.
# See https://www.python.org/psf/license for licensing details.
"""Defused xml.sax"""

from __future__ import annotations

from typing import Any
from xml.sax import ContentHandler, ErrorHandler
from xml.sax import ErrorHandler as _ErrorHandler
from xml.sax import InputSource as _InputSource
from xml.sax.xmlreader import XMLReader

from . import expatreader

__origin__ = "xml.sax"


def parse(
    source: Any,
    handler: ContentHandler,
    errorHandler: ErrorHandler = _ErrorHandler(),
    forbid_dtd: bool = False,
    forbid_entities: bool = True,
    forbid_external: bool = True,
) -> None:
    parser = make_parser()
    parser.setContentHandler(handler)
    parser.setErrorHandler(errorHandler)
    parser.forbid_dtd = forbid_dtd  # type: ignore[attr-defined]
    parser.forbid_entities = forbid_entities  # type: ignore[attr-defined]
    parser.forbid_external = forbid_external  # type: ignore[attr-defined]
    parser.parse(source)


def parseString(
    string: str | bytes,
    handler: ContentHandler,
    errorHandler: ErrorHandler = _ErrorHandler(),
    forbid_dtd: bool = False,
    forbid_entities: bool = True,
    forbid_external: bool = True,
) -> None:
    from io import BytesIO, StringIO

    if errorHandler is None:
        errorHandler = _ErrorHandler()
    parser = make_parser()
    parser.setContentHandler(handler)
    parser.setErrorHandler(errorHandler)
    parser.forbid_dtd = forbid_dtd  # type: ignore[attr-defined]
    parser.forbid_entities = forbid_entities  # type: ignore[attr-defined]
    parser.forbid_external = forbid_external  # type: ignore[attr-defined]

    inpsrc = _InputSource()
    if isinstance(string, str):
        inpsrc.setCharacterStream(StringIO(string))
    else:
        inpsrc.setByteStream(BytesIO(string))
    parser.parse(inpsrc)


def make_parser(parser_list: list[Any] = []) -> XMLReader:
    return expatreader.create_parser()
