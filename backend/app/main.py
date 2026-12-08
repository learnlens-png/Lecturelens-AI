import os, json, secrets, string
from fastapi import FastAPI, HTTPException, Depends, UploadFile, File, Form
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field
from .core import db,init_db,pw_hash,pw_ok,token,user,role,lang,ai_json,ai_config,secret

APP_VERSION="2.5.0"
app=FastAPI(title="LectureLens AI",version=APP_VERSION)
# Support both common local development hostnames and explicit deployment origins.
_origins=os.getenv("FRONTEND_ORIGINS", os.getenv("FRONTEND_ORIGIN", "http://127.0.0.1:8001,http://localhost:8001"))
_allowed_origins=[origin.strip() for origin in _origins.split(",") if origin.strip()]
app.add_middleware(CORSMiddleware,allow_origins=_allowed_origins,allow_methods=["GET","POST","OPTIONS"],allow_headers=["Authorization","Content-Type"],allow_credentials=False)
@app.on_event("startup")
def startup():
    # Fail early rather than allowing the app to issue tokens with a missing/default secret.
    secret()
    init_db()

class Register(BaseModel):
    name:str=Field(min_length=2,max_length=80); email:EmailStr; password:str=Field(min_length=10,max_length=128); role:str
class Login(BaseModel):
    email:EmailStr; password:str
class ClassIn(BaseModel):
    name:str; subject:str
class LectureIn(BaseModel):
    title:str=Field(min_length=2,max_length=160); objectives:list[str]=Field(min_length=1,max_length=30); transcript:str=Field(min_length=20,max_length=100000); language_override:str|None=None
    @classmethod
    def model_validate(cls, obj, *args, **kwargs):
        result=super().model_validate(obj,*args,**kwargs)
        if result.language_override not in (None,"bn","en"): raise ValueError("language_override must be bn or en")
        if any(not item.strip() or len(item)>500 for item in result.objectives): raise ValueError("Objectives must be non-empty and at most 500 characters")
        return result

@app.get("/health")
def health():
    return {"status":"ok","version":APP_VERSION,"ai_configured":bool(os.getenv("LLM_API_KEY") and os.getenv("LLM_MODEL")),"speech_model_configured":bool(os.getenv("LLM_API_KEY") and os.getenv("STT_MODEL"))}

@app.get("/api/ai/readiness")
def ai_readiness():
    """Report configuration presence only; never reveal credentials or claim a provider was tested."""
    key_present=bool(os.getenv("LLM_API_KEY"," ").strip())
    model_present=bool(os.getenv("LLM_MODEL"," ").strip())
    stt_model_present=bool(os.getenv("STT_MODEL"," ").strip())
    base=os.getenv("LLM_BASE_URL","https://api.openai.com/v1").rstrip("/")
    from urllib.parse import urlparse
    return {
        "version":APP_VERSION,
        "chat":{"configured":key_present and model_present,"api_key_present":key_present,"model_present":model_present,"provider_host":urlparse(base).hostname or "custom provider","tested":False},
        "transcription":{"configured":key_present and stt_model_present,"api_key_present":key_present,"model_present":stt_model_present,"tested":False},
        "next_steps":["Configure server-side environment variables.","Sign in as a teacher and run the chat provider test.","Upload a short, consented test recording to validate transcription quality."],
        "security_note":"Credentials remain on the server and are never returned by this endpoint."
    }

@app.post("/api/ai/validate")
async def validate_ai_provider(u=Depends(user)):
    """Make a minimal real chat-completions request and validate its JSON response."""
    role(u,"teacher")
    try:
        raw=await ai_json(
            'Return exactly this JSON object and no other text: {"ok":true,"language":"bn","sample":"প্রস্তুত"}. Do not add fields.',
            {"purpose":"LectureLens AI provider connectivity check","instruction":"Return the required JSON object exactly."}
        )
        parsed=json.loads(raw)
        valid=(isinstance(parsed,dict) and parsed.get("ok") is True and parsed.get("language")=="bn" and parsed.get("sample")=="প্রস্তুত")
        if not valid:
            raise HTTPException(502,"Provider responded, but its JSON output did not pass validation.")
        return {"status":"passed","chat_completion":"passed","json_format":"passed","bengali_output":"passed","note":"This confirms basic provider connectivity only; it does not validate lecture accuracy or transcription."}
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(502,"Provider test failed. Check server configuration and provider availability.")
@app.post("/api/auth/register")
def register(x:Register):
    if x.role not in ("teacher","student"):raise HTTPException(400,"Role must be teacher or student.")
    with db() as c:
        try:
            q=c.execute("INSERT INTO users(name,email,pw,role) VALUES(?,?,?,?)",(x.name,x.email.lower(),pw_hash(x.password),x.role)); uid=q.lastrowid
        except Exception:raise HTTPException(409,"Email already registered.")
    return {"token":token(uid,x.role),"user":{"id":uid,"name":x.name,"role":x.role}}
@app.post("/api/auth/login")
def login(x:Login):
    with db() as c:r=c.execute("SELECT * FROM users WHERE email=?",(x.email.lower(),)).fetchone()
    if not r or not pw_ok(x.password,r["pw"]):raise HTTPException(401,"Incorrect email or password.")
    return {"token":token(r["id"],r["role"]),"user":{"id":r["id"],"name":r["name"],"role":r["role"]}}
@app.get("/api/me")
def me(u=Depends(user)):
    with db() as c:r=c.execute("SELECT id,name,email,role FROM users WHERE id=?",(u["id"],)).fetchone()
    return dict(r)
@app.post("/api/classes")
def create_class(x:ClassIn,u=Depends(user)):
    role(u,"teacher"); code="".join(secrets.choice(string.ascii_uppercase+string.digits) for _ in range(8))
    with db() as c:q=c.execute("INSERT INTO classes(teacher_id,name,subject,code) VALUES(?,?,?,?)",(u["id"],x.name,x.subject,code)); return {"id":q.lastrowid,"join_code":code}
@app.post("/api/classes/join")
def join(x:dict,u=Depends(user)):
    role(u,"student"); code=str(x.get("code","")).upper()
    with db() as c:
        r=c.execute("SELECT id FROM classes WHERE code=?",(code,)).fetchone()
        if not r:raise HTTPException(404,"Class code not found.")
        c.execute("INSERT OR IGNORE INTO enrollments VALUES(?,?)",(r["id"],u["id"]))
    return {"joined":True}
@app.get("/api/classes")
def classes(u=Depends(user)):
    with db() as c:
        if u["role"]=="teacher":rows=c.execute("SELECT id,name,subject,code FROM classes WHERE teacher_id=?",(u["id"],)).fetchall()
        else:rows=c.execute("SELECT c.id,c.name,c.subject FROM classes c JOIN enrollments e ON e.class_id=c.id WHERE e.student_id=?",(u["id"],)).fetchall()
    return [dict(r) for r in rows]
@app.post("/api/classes/{cid}/lectures")
def save_lecture(cid:int,x:LectureIn,u=Depends(user)):
    role(u,"teacher"); language=x.language_override or lang(x.transcript)
    with db() as c:
        own=c.execute("SELECT id FROM classes WHERE id=? AND teacher_id=?",(cid,u["id"])).fetchone()
        if not own:raise HTTPException(404,"Class not found.")
        q=c.execute("INSERT INTO lectures(class_id,title,objectives,transcript,language) VALUES(?,?,?,?,?)",(cid,x.title,json.dumps(x.objectives,ensure_ascii=False),x.transcript,language))
    return {"id":q.lastrowid,"language":language}
@app.get("/api/classes/{cid}/lectures")
def lectures(cid:int,u=Depends(user)):
    with db() as c:
        ok=(c.execute("SELECT 1 FROM classes WHERE id=? AND teacher_id=?",(cid,u["id"])).fetchone() if u["role"]=="teacher" else c.execute("SELECT 1 FROM enrollments WHERE class_id=? AND student_id=?",(cid,u["id"])).fetchone())
        if not ok:raise HTTPException(403,"No access.")
        rows=c.execute("SELECT id,title,language FROM lectures WHERE class_id=? ORDER BY id DESC",(cid,)).fetchall()
    return [dict(r) for r in rows]
@app.post("/api/audio/transcribe")
async def transcribe(file:UploadFile=File(...),u=Depends(user)):
    role(u,"teacher")
    allowed={"audio/mpeg","audio/mp4","audio/wav","audio/x-wav","audio/webm","audio/ogg","audio/m4a"}
    if file.content_type not in allowed:raise HTTPException(415,"Use MP3, M4A, WAV, WEBM or OGG audio.")
    limit=int(os.getenv("MAX_AUDIO_MB","20"))*1024*1024; data=await file.read(limit+1)
    if not data:raise HTTPException(400,"Empty audio file.")
    if len(data)>limit:raise HTTPException(413,"Audio file is too large.")
    key,base,_=ai_config(); import httpx
    try:
        async with httpx.AsyncClient(timeout=180) as client:
            r=await client.post(base+"/audio/transcriptions",headers={"Authorization":"Bearer "+key},
                data={"model":os.getenv("STT_MODEL","whisper-1")},files={"file":(file.filename or "lecture-audio",data,file.content_type)})
            r.raise_for_status(); text=r.json().get("text","").strip()
        if not text:raise HTTPException(502,"No transcript returned.")
        return {"transcript":text,"review_required":True}
    except httpx.HTTPStatusError as e:raise HTTPException(502,f"Speech provider HTTP {e.response.status_code}")
    except httpx.TimeoutException:raise HTTPException(504,"Transcription timed out.")
@app.post("/api/lecture/pipeline")
async def audio_pipeline(
    file:UploadFile=File(...),
    title:str=Form(...),
    objectives_json:str=Form(...),
    language_override:str|None=Form(default=None),
    u=Depends(user),
):
    """Transcribe audio, analyze objective coverage, and draft MCQs for teacher review.

    This endpoint does not save a lecture or publish a quiz. The teacher reviews
    the transcript and drafts, then uses the existing save/publish endpoints.
    """
    role(u,"teacher")
    try:
        objectives=json.loads(objectives_json)
    except Exception:
        raise HTTPException(400,"objectives_json must be a JSON array of learning objectives.")
    if not isinstance(objectives,list) or not objectives or len(objectives)>30 or any(not isinstance(v,str) or not v.strip() or len(v)>500 for v in objectives):
        raise HTTPException(400,"Provide 1–30 non-empty objectives, each up to 500 characters.")
    if language_override not in (None,"bn","en"):
        raise HTTPException(400,"language_override must be bn or en.")
    if len(title.strip())<2 or len(title)>160:
        raise HTTPException(400,"Title must be 2–160 characters.")
    transcribed=await transcribe(file,u)
    transcript=transcribed["transcript"]
    payload=LectureIn(title=title,objectives=objectives,transcript=transcript,language_override=language_override)
    coverage=await analyze(payload,u)
    assessment=await draft(payload,u)
    return {
        "transcript":transcript,
        "language":coverage["language"],
        "coverage":coverage["results"],
        "coverage_limitation":coverage["limitation"],
        "questions":assessment["questions"],
        "review_required":True,
        "saved":False,
        "published":False,
        "next_step":"Review and correct the transcript, coverage evidence, and every MCQ before saving or publishing.",
    }

@app.post("/api/lecture/analyze")
async def analyze(x:LectureIn,u=Depends(user)):
    role(u,"teacher"); language=x.language_override or lang(x.transcript)
    out=await ai_json(("You analyze transcript coverage only. Return JSON {results:[{status, evidence, confidence}]}, exactly one result per objective and in the same order. status must be covered/partial/not_detected/needs_review. evidence must be an exact verbatim excerpt from transcript or an empty string. Never invent or paraphrase evidence. confidence must be a number from 0 to 1. Do not infer teaching quality or student understanding. Use Bengali explanations when language=bn, otherwise English."),{"title":x.title,"objectives":x.objectives,"transcript":x.transcript,"language":language})
    try:
        raw=json.loads(out)["results"]
        if not isinstance(raw,list) or len(raw)!=len(x.objectives): raise ValueError()
        results=[]
        for i,item in enumerate(raw):
            if not isinstance(item,dict) or item.get("status") not in ("covered","partial","not_detected","needs_review"): raise ValueError()
            evidence=item.get("evidence","")
            if not isinstance(evidence,str): raise ValueError()
            status=item["status"]
            # Guard against fabricated evidence: an excerpt must occur verbatim in the supplied transcript.
            if evidence and evidence not in x.transcript:
                evidence=""; status="needs_review"
            confidence=item.get("confidence",0)
            if isinstance(confidence,bool) or not isinstance(confidence,(int,float)) or not 0<=confidence<=1: raise ValueError()
            results.append({"objective":x.objectives[i],"status":status,"evidence":evidence,"confidence":float(confidence)})
        return {"language":language,"results":results,"limitation":"Transcript coverage does not prove student understanding. Teacher review is required."}
    except Exception: raise HTTPException(502,"AI returned invalid analysis structure.")
def learner_text_matches_language(value, language):
    """Lightweight script check; it catches obvious language mismatches, not translation quality."""
    text = str(value or "")
    has_bn = any("\u0980" <= ch <= "\u09ff" for ch in text)
    has_latin = any(ch.isascii() and ch.isalpha() for ch in text)
    return has_bn if language == "bn" else (has_latin and not has_bn)

@app.post("/api/assessment/draft")
async def draft(x:LectureIn,u=Depends(user)):
    role(u,"teacher"); language=x.language_override or lang(x.transcript)
    learner_language="Bengali" if language=="bn" else "English"
    system=(f"Create exactly 10 MCQs grounded only in the supplied lecture transcript. All learner-facing text (question, four options, explanation) must be in {learner_language}. Return JSON only: {{questions:[{{question,options:[four strings],correct_option_index:0-3,explanation,objective,difficulty}}]}}. Every objective must match one supplied objective exactly. No outside facts, trick questions, or ambiguous answers.")
    out=await ai_json(system,{"title":x.title,"objectives":x.objectives,"transcript":x.transcript,"language":language})
    try:
        qs=json.loads(out)["questions"]
        if not isinstance(qs,list) or len(qs)!=10: raise ValueError()
        clean=[]
        for q in qs:
            if not isinstance(q,dict): raise ValueError()
            question=q.get("question"); options=q.get("options"); answer=q.get("correct_option_index"); explanation=q.get("explanation"); objective=q.get("objective"); difficulty=q.get("difficulty")
            if not isinstance(question,str) or not question.strip() or len(question)>1000: raise ValueError()
            if not isinstance(options,list) or len(options)!=4 or any(not isinstance(o,str) or not o.strip() or len(o)>500 for o in options): raise ValueError()
            if len(set(options))!=4: raise ValueError()
            if type(answer) is not int or answer not in range(4): raise ValueError()
            if not isinstance(explanation,str) or not explanation.strip() or len(explanation)>1500: raise ValueError()
            if objective not in x.objectives or difficulty not in ("basic","conceptual","application"): raise ValueError()
            learner_fields = [question, *options, explanation]
            if not all(learner_text_matches_language(value, language) for value in learner_fields):
                raise ValueError("Learner-facing MCQ text does not match the lecture language.")
            clean.append({"question":question,"options":options,"correct_option_index":answer,"explanation":explanation,"objective":objective,"difficulty":difficulty})
        return {"language":language,"questions":clean,"teacher_review_required":True,"source_policy":"Questions are AI drafts based only on the supplied transcript; teacher approval is required."}
    except Exception: raise HTTPException(502,"AI returned invalid MCQs. Please retry or review the provider output.")
@app.post("/api/classes/{cid}/quizzes")
def publish(cid:int,x:dict,u=Depends(user)):
    role(u,"teacher"); questions=x.get("questions",[]); lid=x.get("lecture_id"); language=x.get("language")
    if not isinstance(questions,list) or not 1<=len(questions)<=15 or language not in ("bn","en"):
        raise HTTPException(400,"Invalid quiz structure.")
    for q in questions:
        if not isinstance(q,dict) or not isinstance(q.get("question"),str) or not q["question"].strip(): raise HTTPException(400,"Each question needs question text.")
        opts=q.get("options"); ans=q.get("correct_option_index")
        if not isinstance(opts,list) or len(opts)!=4 or any(not isinstance(o,str) or not o.strip() for o in opts) or type(ans) is not int or ans not in range(4):
            raise HTTPException(400,"Each MCQ needs four options and one valid answer.")
        if not isinstance(q.get("explanation"),str) or not q["explanation"].strip(): raise HTTPException(400,"Each MCQ needs an explanation.")
        if not all(learner_text_matches_language(value, language) for value in [q["question"], *opts, q["explanation"]]):
            raise HTTPException(400,"MCQ question, options and explanation must match the selected quiz language.")
    with db() as c:
        if not c.execute("SELECT 1 FROM classes WHERE id=? AND teacher_id=?",(cid,u["id"])).fetchone(): raise HTTPException(404,"Class not found.")
        if not c.execute("SELECT 1 FROM lectures WHERE id=? AND class_id=?",(lid,cid)).fetchone(): raise HTTPException(404,"Lecture not found.")
        q=c.execute("INSERT INTO quizzes(lecture_id,questions,language,approved) VALUES(?,?,?,1)",(lid,json.dumps(questions,ensure_ascii=False),language))
    return {"quiz_id":q.lastrowid,"published":True}
@app.get("/api/classes/{cid}/quizzes")
def quizlist(cid:int,u=Depends(user)):
    with db() as c:
        ok=(c.execute("SELECT 1 FROM classes WHERE id=? AND teacher_id=?",(cid,u["id"])).fetchone() if u["role"]=="teacher" else c.execute("SELECT 1 FROM enrollments WHERE class_id=? AND student_id=?",(cid,u["id"])).fetchone())
        if not ok:raise HTTPException(403,"No access.")
        rows=c.execute("SELECT q.id,q.language,l.title FROM quizzes q JOIN lectures l ON l.id=q.lecture_id WHERE l.class_id=? AND q.approved=1",(cid,)).fetchall()
    return [dict(r) for r in rows]
@app.get("/api/quizzes/{qid}")
def get_quiz(qid:int,u=Depends(user)):
    with db() as c:
        r=c.execute("SELECT q.*,l.class_id FROM quizzes q JOIN lectures l ON l.id=q.lecture_id WHERE q.id=? AND q.approved=1",(qid,)).fetchone()
        if not r:raise HTTPException(404,"Quiz not found.")
        ok=(c.execute("SELECT 1 FROM classes WHERE id=? AND teacher_id=?",(r["class_id"],u["id"])).fetchone() if u["role"]=="teacher" else c.execute("SELECT 1 FROM enrollments WHERE class_id=? AND student_id=?",(r["class_id"],u["id"])).fetchone())
        if not ok:raise HTTPException(403,"No access.")
        qs=json.loads(r["questions"])
        if u["role"]=="student":qs=[{k:v for k,v in q.items() if k not in ("correct_option_index","explanation")} for q in qs]
    return {"id":qid,"language":r["language"],"questions":qs}
@app.post("/api/quizzes/{qid}/submit")
def submit(qid:int,x:dict,u=Depends(user)):
    role(u,"student"); answers=x.get("answers",[])
    with db() as c:
        r=c.execute("SELECT q.questions,l.class_id FROM quizzes q JOIN lectures l ON l.id=q.lecture_id WHERE q.id=? AND q.approved=1",(qid,)).fetchone()
        if not r:raise HTTPException(404,"Quiz not found.")
        if not c.execute("SELECT 1 FROM enrollments WHERE class_id=? AND student_id=?",(r["class_id"],u["id"])).fetchone():raise HTTPException(403,"Not enrolled.")
        qs=json.loads(r["questions"])
        if len(answers)!=len(qs) or any(type(a)!=int or a not in range(4) for a in answers):raise HTTPException(400,"Answer all questions.")
        score=sum(a==q["correct_option_index"] for a,q in zip(answers,qs))
        try:c.execute("INSERT INTO attempts(quiz_id,student_id,answers,score,total) VALUES(?,?,?,?,?)",(qid,u["id"],json.dumps(answers),score,len(qs)))
        except Exception:raise HTTPException(409,"Already submitted.")
    return {"score":score,"total":len(qs),"privacy":"Your result is private."}
@app.get("/api/classes/{cid}/analytics")
def analytics(cid:int,u=Depends(user)):
    role(u,"teacher")
    with db() as c:
        if not c.execute("SELECT 1 FROM classes WHERE id=? AND teacher_id=?",(cid,u["id"])).fetchone():raise HTTPException(404,"Class not found.")
        rows=c.execute("SELECT q.id quiz_id,l.title,COUNT(a.id) submissions,ROUND(AVG(a.score*100.0/a.total),1) average_percent FROM quizzes q JOIN lectures l ON l.id=q.lecture_id LEFT JOIN attempts a ON a.quiz_id=q.id WHERE l.class_id=? GROUP BY q.id",(cid,)).fetchall()
    return [dict(r) for r in rows]


# Serve the web frontend from the same origin in hosted deployments. API routes above take precedence.
_FRONTEND_DIR=os.path.abspath(os.path.join(os.path.dirname(__file__), "../../frontend"))
if os.path.isdir(_FRONTEND_DIR):
    app.mount("/", StaticFiles(directory=_FRONTEND_DIR, html=True), name="frontend")
