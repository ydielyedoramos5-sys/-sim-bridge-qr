"""Local educational persistence; no telecom protocols or credentials."""
import json, hashlib, hmac, re, sqlite3
from studio import Lab

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode()

class PersistentLab:
    def __init__(self, path, key):
        if not isinstance(key, bytes) or len(key)<32: raise ValueError('test key must be at least 32 bytes')
        self.key=key
        self.db=sqlite3.connect(path, isolation_level=None)
        self.db.execute('CREATE TABLE IF NOT EXISTS snapshots (seq INTEGER PRIMARY KEY, body TEXT NOT NULL, tag TEXT NOT NULL)')
    def close(self): self.db.close()
    def _load(self):
        lab=Lab(); prev='GENESIS'; seq=0
        for n,body,tag in self.db.execute('SELECT seq,body,tag FROM snapshots ORDER BY seq'):
            expected=hmac.new(self.key,canonical([n,prev,body]),hashlib.sha256).hexdigest()
            if n!=seq+1 or not hmac.compare_digest(tag,expected): raise ValueError('audit integrity failure')
            data=json.loads(body); lab.profiles=data['profiles']; lab.log=[tuple(x) for x in data['log']]; seq=n; prev=tag
        return lab,seq,prev
    def read(self): return self._load()[0]
    def _apply(self, action):
        self.db.execute('BEGIN IMMEDIATE')
        try:
            lab,seq,prev=self._load(); action(lab)
            body=canonical({'profiles':lab.profiles,'log':lab.log}).decode()
            tag=hmac.new(self.key,canonical([seq+1,prev,body]),hashlib.sha256).hexdigest()
            self.db.execute('INSERT INTO snapshots VALUES (?,?,?)',(seq+1,body,tag)); self.db.execute('COMMIT')
        except BaseException:
            self.db.execute('ROLLBACK'); raise
    def create(self, identity):
        if not isinstance(identity,str) or not re.fullmatch(r'LAB-[A-Z0-9-]{1,40}',identity): raise ValueError('synthetic identity required')
        self._apply(lambda lab:lab.create(identity))
    def transition(self, identity, target, authorized=False):
        self._apply(lambda lab:lab.transition(identity,target,authorized))
