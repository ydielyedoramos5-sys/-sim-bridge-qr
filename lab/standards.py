"""Version-awareness matrix; informational only, not a GSMA conformance engine."""
TRACKS = {
    "consumer-v2": {"architecture": "SGP.21 v2.7", "technical": "SGP.22 v2.7", "asn1_note": "AN-2026-05 v1.0"},
    "consumer-v3": {"architecture": "SGP.21 v3.1", "technical": "SGP.22 v3.1", "asn1_note": None},
    "iot": {"architecture": "SGP.31 v1.3", "technical": "SGP.32 v1.3", "asn1_note": None},
}
def get_track(name):
    if name not in TRACKS: raise ValueError("unknown standards track")
    return dict(TRACKS[name])
def check_pair(architecture, technical):
    for name, track in TRACKS.items():
        if (track["architecture"], track["technical"]) == (architecture, technical):
            return {"compatible_pair": True, "track": name, "asn1_note": track["asn1_note"]}
    return {"compatible_pair": False, "track": None, "asn1_note": None}
