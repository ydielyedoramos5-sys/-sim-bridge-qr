"""Offline audit checkpoint. Keep the exported checkpoint independently trusted."""
import hashlib, hmac, json
from persistence import canonical

def export_checkpoint(lab, project, checkpoint_key):
    _, seq, head = lab._load()
    data = {'version': 1, 'project': project, 'seq': seq, 'head': head}
    return {'data': data, 'mac': hmac.new(checkpoint_key, canonical(data), hashlib.sha256).hexdigest()}

def verify_checkpoint(lab, checkpoint, project, checkpoint_key):
    data = checkpoint['data']
    expected = hmac.new(checkpoint_key, canonical(data), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, checkpoint['mac']) or data['project'] != project or data['version'] != 1:
        raise ValueError('invalid checkpoint')
    _, seq, head = lab._load()
    if seq != data['seq'] or not hmac.compare_digest(head, data['head']):
        raise ValueError('history differs from trusted checkpoint')
    return True
