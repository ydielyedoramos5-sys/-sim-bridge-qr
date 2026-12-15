"""Offline, authenticated, redacted summary; not a SAIP package."""
from collections import Counter
from checkpoint import verify_checkpoint
from persistence import canonical
import hashlib, hmac

def export_report(lab, checkpoint, project, key):
    # One SQLite read transaction keeps verification and summary consistent.
    lab.db.execute('BEGIN')
    try:
        verify_checkpoint(lab, checkpoint, project, key)
        state, seq, head = lab._load()
        data = {'format':'SBL-report-1','environment':'OFFLINE-SYNTHETIC',
                'project':project,'sequence':seq,'profiles':len(state.profiles),
                'states':dict(Counter(p[2] for p in state.profiles.values())),
                'events':len(state.log),'head':head}
        return {'data':data,'mac':hmac.new(key,b'SBL-report-1\0'+canonical(data),hashlib.sha256).hexdigest()}
    finally:
        lab.db.execute('ROLLBACK')

def verify_report(report, project, key):
    try:
        data=report['data']
        expected=hmac.new(key,b'SBL-report-1\0'+canonical(data),hashlib.sha256).hexdigest()
        return data['format']=='SBL-report-1' and data['project']==project and hmac.compare_digest(expected,report['mac'])
    except (KeyError,TypeError,ValueError):
        return False
