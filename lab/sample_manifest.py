"""Evidence manifest for authorized laboratory files; never parses profile contents."""
from hashlib import sha256
from pathlib import Path

_ALLOWED = {".der", ".bin", ".asn", ".txt"}

def build_manifest(path, *, source: str, authorization: str, max_size: int = 16_777_216):
    p = Path(path)
    if not p.is_file() or p.is_symlink():
        raise ValueError("sample must be an existing regular, non-symlink file")
    if p.suffix.lower() not in _ALLOWED:
        raise ValueError("unsupported sample extension")
    if not isinstance(source, str) or not source.strip() or len(source) > 512:
        raise ValueError("source must be documented (max 512 characters)")
    if not isinstance(authorization, str) or not authorization.strip() or len(authorization) > 512:
        raise ValueError("authorization basis must be documented")
    size = p.stat().st_size
    if size <= 0 or size > max_size:
        raise ValueError("sample size outside permitted bounds")
    digest = sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return {"schema":"sbl.sample-manifest.v1","filename":p.name,
            "extension":p.suffix.lower(),"size_bytes":size,"sha256":digest.hexdigest(),
            "source":source.strip(),"authorization_basis":authorization.strip(),
            "content_inspected":False,"profile_installed":False}
