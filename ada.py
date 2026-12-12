# 01 · Modelo determinístico
"""Ada de bolso. Python 3.10+. Dados sintéticos. Zero rede ou comandos externos."""
import argparse
import hashlib
import json
import sqlite3
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

def brain(history):
    if not history:
        raise ValueError("sem mensagens")
    last = history[-1]
    if last["role"] == "tool":
        a, b = last["result"]
        return {"answer": f"{a} → {b} · {(b-a)/a:+.0%}" if a else "base zero"}
    return {"call": "liquido", "args": last["rows"], "id": "k1"}

ROWS = [[120, 20], [158, 28]]
REQUEST = {"role":"user", "rows":ROWS}

# 02 · Loop limitado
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
    raise RuntimeError("limite de turnos")

# 03 · Ferramenta com contrato
def gateway(name, args):
    if name != "liquido":
        raise PermissionError(name)
    if not (isinstance(args, list) and len(args)==2 and all(
        isinstance(pair, list) and len(pair)==2 and
        all(type(x) is int and x>=0 for x in pair) for pair in args)):
        raise ValueError("esperava dois pares de inteiros não negativos")
    return [v-d for v,d in args]

# 04 · Checkpoint local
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
            raise ValueError("mesma chave, outra intenção")
    return new

# 05 · Orçamento de contexto em caracteres
def pack(required, optional, limit):
    used = len(required)
    if used > limit:
        raise ValueError("bloco obrigatório grande demais")
    selected = []
    for item in optional:
        if used+1+len(item)<=limit:
            selected.append(item)
            used += len(item)+1
    return "\n".join([required,*selected])

# 06 · Memória com escopo
def eligible(items, org, person, allowed):
    return [m for m in items if m["org"]==org and m["owner"] in (None,person)
            and set(m["channels"])<=set(allowed) and m["active"]]

ITEMS = [
    dict(org="O",owner="Lia",channels=["A"],active=True,text="devoluções em destaque"),
    dict(org="O",owner=None,channels=["A","B"],active=True,text="definição restrita"),
    dict(org="O",owner=None,channels=["A"],active=True,text="receita após estornos"),
]

# 07 · Busca lexical com expansão de sinônimos do domínio
def rank(items, query):
    words = set(query.lower().split())
    expanded = words | ({"estornos"} if "devoluções" in words else set())
    def score(item):
        terms = set(item["text"].lower().split())
        return 2*len(terms & words)+len(terms & expanded)
    return [i["text"] for i in sorted(items,key=score,reverse=True) if score(i)]

# 08 · Porta de execução simulada
class Computer:
    """Dublê de teste. Não isola processos e nunca avalia comandos."""
    def __init__(self, online=True):
        self.online = online
        self.files = {}
    def run(self, agent, name, args):
        if not self.online:
            raise ConnectionError("sem computador")
        result = gateway(name,args)
        self.files[agent] = result
        return result

# 09 · Intenção aprovada por versão
def digest(action):
    data = json.dumps(action,sort_keys=True,separators=(",",":")).encode()
    return hashlib.sha256(data).hexdigest()

def authorize(action, approved_digest, granted):
    if not granted or approved_digest!=digest(action):
        raise PermissionError("aprovação inválida ou acesso revogado")
    return approved_digest

# 10 · Consulta com profundidade limitada
def consult(chain, agent, question):
    if agent in chain or len(chain)>=4:
        raise ValueError("ciclo ou limite")
    if (agent,question)!=("Ivo","métrica"):
        raise ValueError("consulta desconhecida")
    return {"chain":[*chain,agent],"metric":"liquido"}

# 11 · Worker local e destino idempotente simulado
def work(db,key,computer,approval,granted=True,crash=False):
    body, status = db.execute("SELECT body,state FROM runs WHERE id=?",(key,)).fetchone()
    req = json.loads(body)
    if status=="done":
        return "done"
    if not db.execute("SELECT 1 FROM jobs WHERE id=?",(key,)).fetchone():
        raise RuntimeError("job ausente")
    memory = rank(eligible(ITEMS,"O",req["person"],req["allowed"]),"devoluções")
    context = pack("Relatório",memory,80)
    metric = consult(["Ada"],"Ivo","métrica")["metric"]
    def execute(name,args):
        if name!=metric:
            raise PermissionError(name)
        return computer.run("Ada",name,args)
    answer = loop(req,execute)
    action = {"to":req["to"],"version":req["version"],"report":answer,"context":context}
    if approval is None:
        return action
    token = authorize(action,approval,granted)
    with db: # destino simulado com commit separado
        db.execute("INSERT OR IGNORE INTO receipts VALUES(?,?)",(key,token))
        if db.execute("SELECT digest FROM receipts WHERE id=?",(key,)).fetchone()[0]!=token:
            raise ValueError("recibo divergente")
    if crash:
        raise RuntimeError("queda após efeito")
    with db:
        db.execute("UPDATE runs SET state='done' WHERE id=?",(key,))
        db.execute("DELETE FROM jobs WHERE id=?",(key,))
    return "done"

# 12 · Avaliação executável
def exercise(stage):
    machine = Computer()
    request = dict(REQUEST,person="Lia",allowed=["A"],to="equipe",version=3)
    with TemporaryDirectory() as folder:
        path = Path(folder)/"ada.db"
        db = database(path)
        try:
            if stage==1: return brain([REQUEST])
            if stage==2: return loop(REQUEST,lambda *_:[100,130])
            if stage==3: return loop(REQUEST,gateway)
            submit(db,"r1",request)
            if stage==4: return list(db.execute("SELECT id,state FROM runs"))
            if stage==5: return pack("Relatório",["A"*100,"fiscal"],20)
            visible = eligible(ITEMS,"O","Lia",["A"])
            if stage==6: return visible
            if stage==7: return rank(visible,"devoluções")
            if stage==8: return machine.run("Ada","liquido",ROWS)
            if stage==9: return authorize(request,digest(request),True)
            if stage==10: return consult(["Ada"],"Ivo","métrica")
            action = work(db,"r1",machine,None)
            print("Intenção fictícia",action)
            approval = digest(action) # apenas para o cenário simulado
            try:
                work(db,"r1",machine,approval,crash=True)
            except RuntimeError as e:
                if str(e)!="queda após efeito": raise
                print(e)
            db.close()
            db = database(path)
            return work(db,"r1",machine,approval),list(db.execute("SELECT id FROM receipts"))
        finally:
            db.close()

class Checks(unittest.TestCase):
    def test_loop(self):
        self.assertEqual(loop(REQUEST,gateway),"100 → 130 · +30%")
        self.assertEqual(loop(dict(REQUEST,rows=[[0,0],[2,1]]),gateway),"base zero")
        with self.assertRaises(RuntimeError):
            loop(REQUEST,gateway,lambda _:brain([REQUEST]))
    def test_executed(self):
        def fake(h):
            return {"id":"k","executed":[100,130]} if len(h)==1 else brain(h)
        self.assertEqual(loop(REQUEST,None,fake),"100 → 130 · +30%")
    def test_schema(self):
        self.assertRaises(PermissionError,gateway,"outra",ROWS)
        self.assertRaises(ValueError,gateway,"liquido",[[True,1],[1,1]])
    def test_pack(self):
        self.assertEqual(pack("a",["longa","b"],3),"a\nb")
        self.assertRaises(ValueError,pack,"aaa",[],1)
    def test_access(self):
        self.assertEqual(eligible(ITEMS,"O","Lia",[]),[])
        self.assertEqual(eligible(ITEMS,"outra","Lia",["A"]),[])
        self.assertEqual(rank(eligible(ITEMS,"O","Ivo",["A"]),"devoluções"),["receita após estornos"])
    def test_offline(self):
        c=Computer(False)
        self.assertRaises(ConnectionError,c.run,"Ada","liquido",ROWS)
        self.assertEqual(c.files,{})
    def test_policy(self):
        self.assertRaises(PermissionError,authorize,{"v":4},digest({"v":3}),True)
        self.assertRaises(PermissionError,authorize,{},digest({}),False)
        self.assertRaises(ValueError,consult,["Ada","Ivo"],"Ada","métrica")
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
