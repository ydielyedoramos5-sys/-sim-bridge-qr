"""Bounded, read-only DER TLV structural inspector for synthetic fixtures.
Not an ASN.1 schema validator and not a SAIP profile parser.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class TLV:
    tag_class: int
    constructed: bool
    tag_number: int
    length: int
    header_length: int
    total_length: int


def inspect_tlv(data: bytes, offset: int = 0, max_size: int = 1_048_576) -> TLV:
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise TypeError("data must be bytes-like")
    data = bytes(data)
    if len(data) > max_size:
        raise ValueError("input exceeds size limit")
    if offset < 0 or offset >= len(data):
        raise ValueError("offset outside input")
    first = data[offset]
    tag_class, constructed, tag_number = first >> 6, bool(first & 0x20), first & 0x1f
    pos = offset + 1
    if tag_number == 0x1f:
        tag_number = 0
        count = 0
        while True:
            if pos >= len(data):
                raise ValueError("truncated high-tag number")
            b = data[pos]; pos += 1; count += 1
            if count == 1 and (b & 0x7f) == 0:
                raise ValueError("non-minimal high-tag number")
            if count > 5:
                raise ValueError("tag number too large")
            tag_number = (tag_number << 7) | (b & 0x7f)
            if not (b & 0x80):
                break
        if tag_number < 31:
            raise ValueError("non-minimal high-tag encoding")
    if pos >= len(data):
        raise ValueError("missing length")
    first_len = data[pos]; pos += 1
    if first_len < 0x80:
        length = first_len
    else:
        n = first_len & 0x7f
        if n == 0:
            raise ValueError("indefinite length is not DER")
        if n > 4 or pos + n > len(data):
            raise ValueError("invalid or truncated length")
        if data[pos] == 0:
            raise ValueError("non-minimal length")
        length = int.from_bytes(data[pos:pos+n], "big"); pos += n
        if length < 128:
            raise ValueError("long-form length used unnecessarily")
    total = (pos - offset) + length
    if offset + total > len(data):
        raise ValueError("value truncated")
    return TLV(tag_class, constructed, tag_number, length, pos-offset, total)


def inspect_single(data: bytes, max_size: int = 1_048_576) -> TLV:
    item = inspect_tlv(data, 0, max_size)
    if item.total_length != len(data):
        raise ValueError("trailing bytes after top-level TLV")
    return item
