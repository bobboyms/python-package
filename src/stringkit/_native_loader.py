"""Carregamento opcional da extensão C (_native).

A extensão é construída via setuptools quando o pacote é instalado a partir
do código-fonte. Em wheels puros (ou ambientes onde a compilação falhou
porque o módulo é declarado como `optional=True` no setup.py), os atributos
ficam `None` e o código Python deve usar o fallback.
"""

from __future__ import annotations

try:
    from stringkit import _native as _ext  # type: ignore[attr-defined]
except ImportError:
    _ext = None

HAS_NATIVE: bool = _ext is not None

levenshtein = getattr(_ext, "levenshtein", None)
hamming = getattr(_ext, "hamming", None)
count_char = getattr(_ext, "count_char", None)
reverse = getattr(_ext, "reverse", None)
