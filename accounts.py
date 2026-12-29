import os, sqlite3, secrets, re, json
from contextlib import closing
from flask import request, session, abort
from werkzeug.security import generate_password_hash, check_password_hash

def register(app):
    os.makedirs(app.instance_path, exist_ok=True)
    path=os.environ.get('BRIEF_DB',os.path.join(app.instance_path,'brief.sqlite'))
    def connect():
        con=sqlite3.connect(path,timeout=8)
        con.row_factory=sqlite3.Row
        return con
    with closing(connect()) as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS tokens(token TEXT PRIMARY KEY, owner INTEGER);
        CREATE TABLE IF NOT EXISTS config(id INTEGER PRIMARY KEY, secret TEXT);
        CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,email TEXT UNIQUE,name TEXT, password TEXT,motion INTEGER DEFAULT 0);
        CREATE TABLE IF NOT EXISTS briefs(id INTEGER PRIMARY KEY, owner INTEGER, body TEXT);
        """)
        db.execute('INSERT OR IGNORE INTO config VALUES(1,?)',(secrets.token_hex(32),))
        db.commit()
        app.secret_key=db.execute('SELECT secret FROM config').fetchone()[0]
    app.config.update(SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE='Lax',SESSION_COOKIE_SECURE=os.getenv('HTTPS_ONLY')=='1')
    def valid_session():
        with closing(connect()) as db:
            return db.execute('SELECT 1 FROM tokens WHERE owner=? AND token=?',(session.get('uid'),session.get('token'))).fetchone() is not None
    app.valid_session=valid_session
    @app.after_request
    def headers(response):
        response.headers['Cache-Control']='no-store'
        response.headers['X-Frame-Options']='SAMEORIGIN'
        return response
    @app.route('/api/<action>',methods=['GET','POST'])
    def handle(action):
        if request.method=='GET' and action!='me':abort(405)
        if request.method=='POST' and request.headers.get('X-Brief')!='1':abort(403)
        d=request.get_json() if request.method=='POST' else {}
        if not isinstance(d,dict):abort(400)
        name=str(d.get('name','')).strip()[:50]
        email=str(d.get('email','')).strip().lower()
        pw=str(d.get('password',''))
        with closing(connect()) as db, db:
            if action=='logout':
                db.execute('DELETE FROM tokens WHERE token=?',(session.get('token'),))
                session.clear()
                return {'user':None}
            if action=='signup':
                if not name or not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+',email) or len(email)>254 or not 10<=len(pw)<=128:
                    return {'error':'Enter your name, a valid email and a password of 10–128 characters.'},400
                try:
                    db.execute('INSERT INTO users(email,name,password) VALUES(?,?,?)',(email,name,generate_password_hash(pw)))
                except sqlite3.IntegrityError:
                    return {'error':'Email already registered. Sign in instead.'},409
            if action in ('login','signup'):
                row=db.execute('SELECT * FROM users WHERE email=?',(email,)).fetchone()
                if not row or not check_password_hash(row['password'],pw):
                    return {'error':'Incorrect email or password.'},401
                session.clear()
                session['uid']=row['id']
                session['email']=email
                session['token']=secrets.token_hex(32)
                db.execute('INSERT INTO tokens VALUES(?,?)',(session['token'],row['id']))
            uid=session.get('uid')
            if not uid:
                if action=='me':return {'user':None}
                abort(401)
            if action not in ('login','signup') and not valid_session():
                session.clear()
                abort(401)
            if action in ('password','remove'):
                row=db.execute('SELECT password FROM users WHERE id=?',(uid,)).fetchone()
                if not check_password_hash(row[0],pw):return {'error':'Incorrect current password.'},400
                if action=='remove':
                    db.execute('DELETE FROM tokens WHERE owner=?',(uid,))
                    db.execute('DELETE FROM briefs WHERE owner=?',(uid,))
                    db.execute('DELETE FROM users WHERE id=?',(uid,))
                    session.clear()
                    return {'user':None}
                new=str(d.get('new',''))
                if not 10<=len(new)<=128:return {'error':'Use 10–128 characters.'},400
                db.execute('DELETE FROM tokens WHERE owner=? AND token!=?',(uid,session['token']))
                db.execute('UPDATE users SET password=? WHERE id=?',(generate_password_hash(new),uid))
            if action=='rename':
                if not name:abort(400)
                db.execute("UPDATE briefs SET body=json_set(body,'$.title',?) WHERE owner=? AND id=?",(name,uid,d.get('id')))
            if action=='settings':
                if not name:return {'error':'Enter a display name.'},400
                db.execute('UPDATE users SET name=?,motion=? WHERE id=?',(name,int(bool(d.get('motion'))),uid))
            if action=='save':
                data=d.get('doc')
                if not isinstance(data,dict) or not isinstance(data.get('source'),str) or not isinstance(data.get('rows'),list):abort(400)
                data.pop('savedAt',None)
                last=db.execute('SELECT body FROM briefs WHERE owner=? ORDER BY id DESC LIMIT 1',(uid,)).fetchone()
                prev=json.loads(last[0]) if last else {}
                prev.pop('savedAt',None)
                if prev!=data:
                    import time
                    data['savedAt']=int(time.time()*1000)
                    db.execute('INSERT INTO briefs(owner,body) VALUES(?,?)',(uid,json.dumps(data)))
            if action=='delete':
                db.execute('DELETE FROM briefs WHERE owner=? AND id=?',(uid,d.get('id')))
            user=dict(db.execute('SELECT name,email,motion FROM users WHERE id=?',(uid,)).fetchone())
            return {'user':user,'files':[{'id':r[0],'doc':json.loads(r[1])} for r in db.execute('SELECT id,body FROM briefs WHERE owner=? ORDER BY id DESC',(uid,))]}
