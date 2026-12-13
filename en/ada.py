# 01 · Deterministic model
"""Pocket Ada. Python 3.10+. Synthetic data. No network or external commands."""
import argparse
import hashlib
import json
import sqlite3
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

def brain(history):
    if not history:
        raise ValueError("no messages")
    last = history[-1]
    if last["role"] == "tool":
        a, b = last["result"]
        return {"answer": f"{a} → {b} · {(b-a)/a:+.0%}" if a else "zero base"}
    return {"call": "net_revenue", "args": last["rows"], "id": "k1"}

ROWS = [[120, 20], [158, 28]]
REQUEST = {"role":"user", "rows":ROWS}

# 02 · Bounded loop
def loop(message, execute, predict=brain, limit=3):
    history = [message]
    for _ in range(limit):
        event = predict(history)
        if "answer" in event:
            return event["answer"]
        if "executed" in event:
            result = event["executed"]
        else:
            result = execute(event["call"], event["args"])
        history.extend([event, {"role":"tool", "id":event["id"], "result":result}])
    raise RuntimeError("turn limit")

# 03 · Tool contract
def gateway(name, args):
    if name != "net_revenue":
        raise PermissionError(name)
    if not (isinstance(args, list) and len(args)==2 and all(
        isinstance(pair, list) and len(pair)==2 and
        all(type(x) is int and x>=0 for x in pair) for pair in args)):
        raise ValueError("expected two pairs of nonnegative integers")
    return [v-d for v,d in args]

# 04 · Local checkpoint
def database(path=":memory:"):
    db = sqlite3.connect(path)
    db.executescript("""
      CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY, body TEXT, state TEXT);
      CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY);
      CREATE TABLE IF NOT EXISTS receipts(id TEXT PRIMARY KEY, digest TEXT);
    """)
    return db

def submit(db, key, request):
    body = json.dumps(request, sort_keys=True)
    with db:
        new = db.execute("INSERT OR IGNORE INTO runs VALUES(?,?,'queued')",(key,body)).rowcount
        if new:
            db.execute("INSERT INTO jobs VALUES(?)",(key,))
        elif db.execute("SELECT body FROM runs WHERE id=?",(key,)).fetchone()[0]!=body:
            raise ValueError("same key, different intent")
    return new

# 05 · Character budget
def pack(required, optional, limit):
    used = len(required)
    if used > limit:
        raise ValueError("mandatory block too large")
    selected = []
    for item in optional:
        if used+1+len(item)<=limit:
            selected.append(item)
            used += len(item)+1
    return "\n".join([required,*selected])

# 06 · Scoped memory
def eligible(items, org, person, allowed):
    return [m for m in items if m["org"]==org and m["owner"] in (None,person)
            and set(m["channels"])<=set(allowed) and m["active"]]

ITEMS = [
    dict(org="O",owner="Lia",channels=["A"],active=True,text="highlight returns"),
    dict(org="O",owner=None,channels=["A","B"],active=True,text="restricted definition"),
    dict(org="O",owner=None,channels=["A"],active=True,text="revenue after refunds"),
]

# 07 · Lexical search with domain synonyms
def rank(items, query):
    words = set(query.lower().split())
    expanded = words | ({"refunds"} if "returns" in words else set())
    def score(item):
        terms = set(item["text"].lower().split())
        return 2*len(terms & words)+len(terms & expanded)
    return [i["text"] for i in sorted(items,key=score,reverse=True) if score(i)]

# 08 · Simulated execution interface
class Computer:
    """Test double. Provides no process isolation and never evaluates commands."""
    def __init__(self, online=True):
        self.online = online
        self.files = {}
    def run(self, agent, name, args):
        if not self.online:
            raise ConnectionError("no computer")
        result = gateway(name,args)
        self.files[agent] = result
        return result

# 09 · Version-bound approval
def digest(action):
    data = json.dumps(action,sort_keys=True,separators=(",",":")).encode()
    return hashlib.sha256(data).hexdigest()

def authorize(action, approved_digest, granted):
    if not granted or approved_digest!=digest(action):
        raise PermissionError("invalid approval or revoked access")
    return approved_digest

# 10 · Depth-limited consultation
def consult(chain, agent, question):
    if agent in chain or len(chain)>=4:
        raise ValueError("cycle or limit")
    if (agent,question)!=("Ivo","metric"):
        raise ValueError("unknown consultation")
    return {"chain":[*chain,agent],"metric":"net_revenue"}

# 11 · Local worker and simulated idempotent destination
def work(db,key,computer,approval,granted=True,crash=False):
    body, status = db.execute("SELECT body,state FROM runs WHERE id=?",(key,)).fetchone()
    req = json.loads(body)
    if status=="done":
        return "done"
    if not db.execute("SELECT 1 FROM jobs WHERE id=?",(key,)).fetchone():
        raise RuntimeError("missing job")
    memory = rank(eligible(ITEMS,"O",req["person"],req["allowed"]),"returns")
    context = pack("Report",memory,80)
    metric = consult(["Ada"],"Ivo","metric")["metric"]
    def execute(name,args):
        if name!=metric:
            raise PermissionError(name)
        return computer.run("Ada",name,args)
    answer = loop(req,execute)
    action = {"to":req["to"],"version":req["version"],"report":answer,"context":context}
    if approval is None:
        return action
    token = authorize(action,approval,granted)
    with db: # simulated destination with separate commit
        db.execute("INSERT OR IGNORE INTO receipts VALUES(?,?)",(key,token))
        if db.execute("SELECT digest FROM receipts WHERE id=?",(key,)).fetchone()[0]!=token:
            raise ValueError("receipt mismatch")
    if crash:
        raise RuntimeError("crash after effect")
    with db:
        db.execute("UPDATE runs SET state='done' WHERE id=?",(key,))
        db.execute("DELETE FROM jobs WHERE id=?",(key,))
    return "done"

# 12 · Executable evaluation
def exercise(stage):
    machine = Computer()
    request = dict(REQUEST,person="Lia",allowed=["A"],to="team",version=3)
    with TemporaryDirectory() as folder:
        path = Path(folder)/"ada.db"
        db = database(path)
        try:
            if stage==1: return brain([REQUEST])
            if stage==2: return loop(REQUEST,lambda *_:[100,130])
            if stage==3: return loop(REQUEST,gateway)
            submit(db,"r1",request)
            if stage==4: return list(db.execute("SELECT id,state FROM runs"))
            if stage==5: return pack("Report",["A"*100,"fiscal"],20)
            visible = eligible(ITEMS,"O","Lia",["A"])
            if stage==6: return visible
            if stage==7: return rank(visible,"returns")
            if stage==8: return machine.run("Ada","net_revenue",ROWS)
            if stage==9: return authorize(request,digest(request),True)
            if stage==10: return consult(["Ada"],"Ivo","metric")
            action = work(db,"r1",machine,None)
            print("Simulated intent",action)
            approval = digest(action) # only for the simulated scenario
            try:
                work(db,"r1",machine,approval,crash=True)
            except RuntimeError as e:
                if str(e)!="crash after effect": raise
                print(e)
            db.close()
            db = database(path)
            return work(db,"r1",machine,approval),list(db.execute("SELECT id FROM receipts"))
        finally:
            db.close()

class Checks(unittest.TestCase):
    def test_loop(self):
        self.assertEqual(loop(REQUEST,gateway),"100 → 130 · +30%")
        self.assertEqual(loop(dict(REQUEST,rows=[[0,0],[2,1]]),gateway),"zero base")
        with self.assertRaises(RuntimeError):
            loop(REQUEST,gateway,lambda _:brain([REQUEST]))
    def test_executed(self):
        def fake(h):
            return {"id":"k","executed":[100,130]} if len(h)==1 else brain(h)
        self.assertEqual(loop(REQUEST,None,fake),"100 → 130 · +30%")
    def test_schema(self):
        self.assertRaises(PermissionError,gateway,"other",ROWS)
        self.assertRaises(ValueError,gateway,"net_revenue",[[True,1],[1,1]])
    def test_pack(self):
        self.assertEqual(pack("a",["longa","b"],3),"a\nb")
        self.assertRaises(ValueError,pack,"aaa",[],1)
    def test_access(self):
        self.assertEqual(eligible(ITEMS,"O","Lia",[]),[])
        self.assertEqual(eligible(ITEMS,"other","Lia",["A"]),[])
        self.assertEqual(rank(eligible(ITEMS,"O","Ivo",["A"]),"returns"),["revenue after refunds"])
    def test_offline(self):
        c=Computer(False)
        self.assertRaises(ConnectionError,c.run,"Ada","net_revenue",ROWS)
        self.assertEqual(c.files,{})
    def test_policy(self):
        self.assertRaises(PermissionError,authorize,{"v":4},digest({"v":3}),True)
        self.assertRaises(PermissionError,authorize,{},digest({}),False)
        self.assertRaises(ValueError,consult,["Ada","Ivo"],"Ada","metric")
    def test_submit(self):
        db=database()
        try:
            self.assertEqual(submit(db,"r",REQUEST),1)
            self.assertEqual(submit(db,"r",REQUEST),0)
            self.assertRaises(ValueError,submit,db,"r",{})
            self.assertEqual(list(db.execute("SELECT * FROM jobs")),[("r",)])
        finally: db.close()
    def test_replay(self):
        self.assertEqual(exercise(11),("done",[("r1",)]))

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("stage",type=int,choices=range(1,13),nargs="?",default=12)
    stage=parser.parse_args().stage
    if stage==12:
        unittest.main(argv=["ada"],verbosity=2)
    else:
        print(exercise(stage))
