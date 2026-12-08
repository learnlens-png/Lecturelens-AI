import os, sqlite3, secrets, string, time, json, base64, hashlib, hmac
from pathlib import Path

# Load a private backend/.env file when present; process environment always takes precedence.
try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parents[1] / ".env", override=False)
except ImportError:
    pass
from contextlib import contextmanager
from fastapi import HTTPException, Header

DB_PATH=os.getenv("DATABASE_PATH","./lecturelens.db")
@contextmanager
def db():
    Path(DB_PATH).parent.mkdir(parents=True,exist_ok=True)
    c=sqlite3.connect(DB_PATH); c.row_factory=sqlite3.Row
    c.execute("PRAGMA foreign_keys=ON")
    try:
        yield c
        c.commit()
    except Exception:
        c.rollback()
        raise
    finally:
        c.close()

def init_db():
    with db() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,name TEXT NOT NULL,email TEXT UNIQUE NOT NULL,pw TEXT NOT NULL,role TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS classes(id INTEGER PRIMARY KEY,teacher_id INTEGER NOT NULL REFERENCES users(id),name TEXT NOT NULL,subject TEXT NOT NULL,code TEXT UNIQUE NOT NULL);
        CREATE TABLE IF NOT EXISTS enrollments(class_id INTEGER REFERENCES classes(id) ON DELETE CASCADE,student_id INTEGER REFERENCES users(id) ON DELETE CASCADE,PRIMARY KEY(class_id,student_id));
        CREATE TABLE IF NOT EXISTS lectures(id INTEGER PRIMARY KEY,class_id INTEGER REFERENCES classes(id) ON DELETE CASCADE,title TEXT NOT NULL,objectives TEXT NOT NULL,transcript TEXT NOT NULL,language TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS quizzes(id INTEGER PRIMARY KEY,lecture_id INTEGER REFERENCES lectures(id) ON DELETE CASCADE,questions TEXT NOT NULL,language TEXT NOT NULL,approved INTEGER NOT NULL DEFAULT 0);
        CREATE TABLE IF NOT EXISTS attempts(id INTEGER PRIMARY KEY,quiz_id INTEGER REFERENCES quizzes(id),student_id INTEGER REFERENCES users(id),answers TEXT NOT NULL,score INTEGER NOT NULL,total INTEGER NOT NULL,UNIQUE(quiz_id,student_id));
        """)
def pw_hash(p):
    salt=secrets.token_bytes(16); d=hashlib.pbkdf2_hmac("sha256",p.encode(),salt,310000)
    return base64.urlsafe_b64encode(salt).decode()+"$"+base64.urlsafe_b64encode(d).decode()
def pw_ok(p,s):
    try:
        a,b=s.split("$"); salt=base64.urlsafe_b64decode(a); expected=base64.urlsafe_b64decode(b)
        return hmac.compare_digest(hashlib.pbkdf2_hmac("sha256",p.encode(),salt,310000),expected)
    except Exception:return False
def secret():
    s=os.getenv("APP_SECRET","")
    if len(s)<32 or s in {"replace-with-random-secret-at-least-32-characters", "change-me", "your-secret-here"}:
        raise HTTPException(500,"Configure a unique APP_SECRET with at least 32 characters.")
    return s.encode()
def token(uid,role):
    p=base64.urlsafe_b64encode(json.dumps({"id":uid,"role":role,"exp":int(time.time())+86400}).encode()).decode().rstrip("=")
    return p+"."+hmac.new(secret(),p.encode(),hashlib.sha256).hexdigest()
def user(authorization:str|None=Header(default=None)):
    try:
        if not authorization or not authorization.startswith("Bearer "): raise ValueError()
        p,s=authorization.removeprefix("Bearer ").split(".")
        if not hmac.compare_digest(s,hmac.new(secret(),p.encode(),hashlib.sha256).hexdigest()):raise ValueError()
        d=json.loads(base64.urlsafe_b64decode(p+"="*(-len(p)%4)))
        if d["exp"]<time.time():raise ValueError()
        return {"id":int(d["id"]),"role":d["role"]}
    except Exception:raise HTTPException(401,"Please sign in again.")
def role(u,r):
    if u["role"]!=r:raise HTTPException(403,f"{r.title()} account required.")
def lang(text):
    bn=sum('\u0980'<=x<='\u09ff' for x in text); en=sum(x.isascii() and x.isalpha() for x in text)
    return "bn" if bn>=en else "en"
def ai_config():
    key=os.getenv("LLM_API_KEY","").strip(); base=os.getenv("LLM_BASE_URL","https://api.openai.com/v1").rstrip("/"); model=os.getenv("LLM_MODEL","").strip()
    if not key or not model:raise HTTPException(503,"AI is not configured. Set LLM_API_KEY and LLM_MODEL on the server.")
    return key,base,model
async def ai_json(system,payload):
    import httpx
    key,base,model=ai_config()
    try:
        async with httpx.AsyncClient(timeout=100) as x:
            r=await x.post(base+"/chat/completions",headers={"Authorization":"Bearer "+key},
                json={"model":model,"temperature":0.2,"response_format":{"type":"json_object"},
                "messages":[{"role":"system","content":system},{"role":"user","content":json.dumps(payload,ensure_ascii=False)}]})
            r.raise_for_status(); return r.json()["choices"][0]["message"]["content"]
    except httpx.HTTPStatusError as e:raise HTTPException(502,f"AI provider HTTP {e.response.status_code}")
    except httpx.TimeoutException:raise HTTPException(504,"AI request timed out.")
    except Exception:raise HTTPException(502,"AI returned invalid output.")
