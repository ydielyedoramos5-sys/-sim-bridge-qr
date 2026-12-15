"""Offline educational lifecycle model; not a GSMA profile implementation."""
import hashlib, json
class Lab:
    def __init__(self): self.profiles={}; self.log=[]
    def create(self, identity):
        if not identity.startswith('LAB-') or identity in self.profiles: raise ValueError('identity rejected')
        payload=json.dumps({'identity':identity,'network':'OFFLINE'},sort_keys=True)
        self.profiles[identity]=[payload,hashlib.sha256(payload.encode()).hexdigest(),'created']; self.log.append((identity,'created'))
    def transition(self, identity, target, authorized=False):
        p=self.profiles[identity]
        if hashlib.sha256(p[0].encode()).hexdigest()!=p[1]: raise ValueError('integrity failure')
        if (p[2],target) not in [('created','validated'),('validated','installed'),('installed','active'),('active','disabled')]: raise ValueError('invalid transition')
        if target=='installed' and not authorized: raise ValueError('authorization required')
        p[2]=target; self.log.append((identity,target))
