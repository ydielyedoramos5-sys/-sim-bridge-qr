"""Strict decoder for OBJECT IDENTIFIER contents in bounded DER fixtures.

This module decodes only OID arcs. It does not interpret SAIP schemas or profiles.
"""

def decode_oid_content(content: bytes, max_octets: int = 256, max_arcs: int = 64) -> str:
    if not isinstance(content, (bytes, bytearray, memoryview)):
        raise TypeError('content must be bytes-like')
    data = bytes(content)
    if not data:
        raise ValueError('empty OBJECT IDENTIFIER')
    if len(data) > max_octets:
        raise ValueError('OID exceeds octet limit')
    subids = []
    value = 0
    in_arc = False
    for b in data:
        if not in_arc and b == 0x80:
            raise ValueError('non-minimal base-128 subidentifier')
        in_arc = True
        value = (value << 7) | (b & 0x7f)
        if value.bit_length() > 63:
            raise ValueError('OID arc too large')
        if not (b & 0x80):
            subids.append(value)
            if len(subids) > max_arcs:
                raise ValueError('OID exceeds arc limit')
            value = 0
            in_arc = False
    if in_arc:
        raise ValueError('truncated base-128 subidentifier')
    first = subids.pop(0)
    if first < 40:
        arcs = [0, first]
    elif first < 80:
        arcs = [1, first - 40]
    else:
        arcs = [2, first - 80]
    arcs.extend(subids)
    if len(arcs) > max_arcs:
        raise ValueError('OID exceeds arc limit')
    return '.'.join(str(x) for x in arcs)
