#!/usr/bin/env python3
"""Revisor en frio: chequeo mecanico + espejo Python con u64 chequeado.
Parsea lib.blood (namespace, pub/priv fn, let, if/else, test/assert) y
reevalua cada assert con aritmetica u64 chequeada (overflow/underflow/div0)."""
import pathlib, re, sys, collections
BASE = pathlib.Path(__file__).parent/"pkgs"
MAX = 2**64-1
issues=[]  # (sev,pkg,msg)
def iss(sev,pkg,msg): issues.append((sev,pkg,msg))

# ---------- tokenizer / parser ----------
TOKEN_RE=re.compile(r'\s*(?:(//[^\n]*)|("(?:[^"\\]|\\.)*")|(\d+)|([A-Za-z_][A-Za-z0-9_]*)|(==|!=|>=|<=|&&|\|\||->|[(){}<>\+\-\*/%,:;=!]))')
def tokenize(src):
    toks=[]; i=0
    while i<len(src):
        if src[i].isspace(): i+=1; continue
        m=TOKEN_RE.match(src,i)
        if not m: raise SyntaxError(f"token invalido en {src[i:i+20]!r}")
        i=m.end()
        comment,string,num,ident,sym=m.groups()
        if comment: continue
        if string: toks.append(('str',string[1:-1]))
        elif num: toks.append(('num',int(num)))
        elif ident: toks.append(('id',ident))
        else: toks.append(('sym',sym))
    toks.append(('eof','')); return toks

class P:
    def __init__(self,toks): self.t=toks; self.i=0
    def peek(self): return self.t[self.i]
    def next(self):
        x=self.t[self.i]; self.i+=1; return x
    def expect(self,val):
        k,v=self.next()
        if v!=val: raise SyntaxError(f"esperaba {val!r}, vino {v!r}")
    def accept(self,val):
        if self.peek()[1]==val: self.i+=1; return True
        return False

# AST nodes: tuples
def parse_expr(p): return parse_or(p)
def parse_or(p):
    n=parse_and(p)
    while p.accept('||'): n=('bin','||',n,parse_and(p))
    return n
def parse_and(p):
    n=parse_cmp(p)
    while p.accept('&&'): n=('bin','&&',n,parse_cmp(p))
    return n
def parse_cmp(p):
    n=parse_add(p)
    while p.peek()[1] in ('==','!=','<','>','<=','>='):
        op=p.next()[1]; n=('bin',op,n,parse_add(p))
    return n
def parse_add(p):
    n=parse_mul(p)
    while p.peek()[1] in ('+','-'):
        op=p.next()[1]; n=('bin',op,n,parse_mul(p))
    return n
def parse_mul(p):
    n=parse_unary(p)
    while p.peek()[1] in ('*','/','%'):
        op=p.next()[1]; n=('bin',op,n,parse_unary(p))
    return n
def parse_unary(p):
    if p.accept('!'): return ('not',parse_unary(p))
    if p.accept('-'): return ('neg',parse_unary(p))
    return parse_primary(p)
def parse_block(p):
    p.expect('{'); lets=[]
    while p.peek()[1]=='let':
        p.next(); name=p.next()[1]
        typ=None
        if p.accept(':'): typ=p.next()[1]
        p.expect('='); lets.append((name,typ,parse_expr(p))); p.accept(';')
    body=parse_expr(p); p.expect('}')
    return ('block',lets,body)
def parse_primary(p):
    k,v=p.next()
    if k=='num': return ('num',v)
    if v=='(':
        n=parse_expr(p); p.expect(')'); return n
    if v=='if':
        cond=parse_expr(p); then=parse_block(p); p.expect('else')
        if p.peek()[1]=='if':
            els=parse_primary(p)  # else if
        else:
            els=parse_block(p)
        return ('if',cond,then,els)
    if k=='id':
        if v=='true': return ('bool',True)
        if v=='false': return ('bool',False)
        if p.accept('('):
            args=[]
            if p.peek()[1]!=')':
                args.append(parse_expr(p))
                while p.accept(','): args.append(parse_expr(p))
            p.expect(')'); return ('call',v,args)
        return ('var',v)
    raise SyntaxError(f"primario inesperado {v!r}")

def parse_lib(src):
    p=P(tokenize(src)); funcs={}; order=[]; asserts=[]; ns=None; testnames=[]
    while p.peek()[0]!='eof':
        k,v=p.peek()
        if v=='namespace':
            p.next(); ns=p.next()[1]
            if p.peek()[1]==';': raise SyntaxError("namespace con ;")
        elif v in ('pub','priv'):
            vis=p.next()[1]; p.expect('fn'); name=p.next()[1]; p.expect('(')
            params=[]
            if p.peek()[1]!=')':
                while True:
                    pn=p.next()[1]; p.expect(':'); pt=p.next()[1]; params.append((pn,pt))
                    if not p.accept(','): break
            p.expect(')'); p.expect('->'); ret=p.next()[1]
            body=parse_block(p)
            funcs[name]=dict(vis=vis,params=params,ret=ret,body=body); order.append(name)
        elif v=='test':
            p.next(); testnames.append(p.next()[1]); p.expect('{')
            while p.peek()[1]!='}':
                p.expect('assert')
                if p.peek()[1]=='(': raise SyntaxError("assert con parentesis inicial")
                asserts.append(parse_expr(p)); p.accept(';')
            p.expect('}')
        else:
            raise SyntaxError(f"tope inesperado {v!r}")
    return ns,funcs,order,asserts,testnames

class U64Error(Exception): pass
def chk(x,what):
    if isinstance(x,bool) or not isinstance(x,int): raise U64Error(f"{what}: no u64 {x!r}")
    if x<0: raise U64Error(f"{what}: underflow {x}")
    if x>MAX: raise U64Error(f"{what}: overflow u64 {x}")
    return x

def ev(node,env,funcs,depth=0):
    if depth>200: raise U64Error("recursion")
    t=node[0]
    if t=='num': return chk(node[1],'literal')
    if t=='bool': return node[1]
    if t=='var': return env[node[1]]
    if t=='not': return not ev(node[1],env,funcs,depth+1)
    if t=='neg': return chk(-ev(node[1],env,funcs,depth+1),'negacion')
    if t=='if':
        c=ev(node[1],env,funcs,depth+1)
        return ev(node[2] if c else node[3],env,funcs,depth+1)
    if t=='block':
        e=dict(env)
        for name,typ,expr in node[1]:
            val=ev(expr,e,funcs,depth+1)
            if typ=='u64': chk(val,f"let {name}")
            e[name]=val
        return ev(node[2],e,funcs,depth+1)
    if t=='call':
        name,args=node[1],node[2]
        if name not in funcs: raise U64Error(f"llamada desconocida {name}")
        f=funcs[name]
        vals=[ev(a,env,funcs,depth+1) for a in args]
        if len(vals)!=len(f['params']): raise U64Error(f"{name}: aridad")
        e={}
        for (pn,pt),val in zip(f['params'],vals):
            if pt=='u64': chk(val,f"{name}({pn})")
            e[pn]=val
        r=ev(f['body'],e,funcs,depth+1)
        if f['ret']=='u64': chk(r,f"retorno {name}")
        elif f['ret']=='bool' and not isinstance(r,bool): raise U64Error(f"retorno {name} no bool")
        return r
    if t=='bin':
        op=node[1]
        if op=='&&': return bool(ev(node[2],env,funcs,depth+1)) and bool(ev(node[3],env,funcs,depth+1))
        if op=='||': return bool(ev(node[2],env,funcs,depth+1)) or bool(ev(node[3],env,funcs,depth+1))
        a=ev(node[2],env,funcs,depth+1); b=ev(node[3],env,funcs,depth+1)
        if op=='==': return a==b
        if op=='!=': return a!=b
        if op=='<': return a<b
        if op=='>': return a>b
        if op=='<=': return a<=b
        if op=='>=': return a>=b
        chk(a,op); chk(b,op)
        if op=='+': return chk(a+b,'suma')
        if op=='-': return chk(a-b,'resta')
        if op=='*': return chk(a*b,'producto')
        if op=='/':
            if b==0: raise U64Error("division por cero")
            return a//b
        if op=='%':
            if b==0: raise U64Error("modulo por cero")
            return a%b
    raise U64Error(f"nodo {node}")

def walk_ops(node,acc):
    if isinstance(node,tuple):
        if node and node[0]=='bin': acc.append(node[1])
        for x in node[1:]: walk_ops(x,acc)
    elif isinstance(node,list):
        for x in node: walk_ops(x,acc)

# ---------- chequeo de paquetes ----------
pkgdirs=sorted([d for d in BASE.glob("*/*") if d.is_dir()])
print(f"paquetes={len(pkgdirs)}")
names=[]; namespaces=[]; pubnames=collections.defaultdict(list); privnames=collections.defaultdict(list)
tot_files=tot_asserts=tot_pub=tot_priv=0; assert_ok=assert_bad=0
for d in pkgdirs:
    rel=str(d.relative_to(BASE)); num=int(d.name[:2])
    files=sorted(f.name for f in d.iterdir() if f.is_file()); tot_files+=len(files)
    if files!=['README.md','lib.blood','package.blood']:
        iss('ALTA',rel,f"archivos={files}")
    pkg=(d/'package.blood').read_text(); lib=(d/'lib.blood').read_text(); readme=(d/'README.md').read_text()
    m=re.search(r'Package\s*\{\s*name:\s*"([^"]+)"\s*src:\s*"\."\s*caps:\s*\[\]\s*\}',pkg)
    if not m: iss('ALTA',rel,f"package.blood no calza patron: {pkg.strip()!r}"); name='?'
    else: name=m.group(1)
    prefix='idi' if num<=10 else 'com'
    if not re.fullmatch(rf'{prefix}{num:02d}_[a-z0-9_]+',name or ''):
        iss('ALTA',rel,f"nombre paquete {name!r} no es {prefix}{num:02d}_...")
    names.append(name)
    # lib sin comentarios para println/dbg
    lib_nc=re.sub(r'//[^\n]*','',lib)
    for bad in ('println','dbg','print','panic'):
        if re.search(r'\b'+bad+r'\b',lib_nc): iss('ALTA',rel,f"contiene {bad}")
    if re.search(r'\bassert\s*\(',lib_nc): iss('MEDIA',rel,"assert con parentesis")
    # estilo ; en asserts / let
    assert_lines=[l.strip() for l in lib.splitlines() if re.match(r'\s*assert\b',l)]
    semi=sum(l.endswith(';') for l in assert_lines)
    let_lines=[l.strip() for l in lib.splitlines() if re.match(r'\s*let\b',l)]
    try:
        ns,funcs,order,asserts,testnames=parse_lib(lib)
    except Exception as e:
        iss('ALTA',rel,f"parseo espejo fallo: {e}"); print(rel,"PARSE FAIL",e); continue
    namespaces.append(ns)
    if ns!=name: iss('ALTA',rel,f"namespace {ns!r} != paquete {name!r}")
    if testnames!=['casos']: iss('ALTA',rel,f"test blocks={testnames}")
    pubs=[n for n in order if funcs[n]['vis']=='pub']; privs=[n for n in order if funcs[n]['vis']=='priv']
    tot_pub+=len(pubs); tot_priv+=len(privs); tot_asserts+=len(asserts)
    if not pubs: iss('ALTA',rel,"sin pub fn")
    if not privs: iss('MEDIA',rel,"sin helper priv")
    for n in pubs: pubnames[n].append(rel)
    for n in privs: privnames[n].append(rel)
    for n in order:
        f=funcs[n]
        types=[pt for _,pt in f['params']]+[f['ret']]
        if any(t not in ('u64','bool') for t in types):
            iss('ALTA',rel,f"{n} tipos {types}")
    # README
    if not re.search(rf'\b{re.escape(name)}\.[a-z0-9_]+\(',readme):
        iss('MEDIA',rel,"README sin ejemplo calificado nombre.funcion(")
    else:
        ex=re.findall(rf'\b{re.escape(name)}\.([a-z0-9_]+)\(',readme)
        for fn in ex:
            if fn not in pubs: iss('MEDIA',rel,f"ejemplo README llama no-pub {fn}")
    if 'MIT' not in readme: iss('MEDIA',rel,"README sin MIT propia")
    if not (('PSF' in readme and 'https://docs.python.org/release/3.12.0/license.html' in readme) or 'agenciaisbn.es' in readme or 'issn.org/es' in readme):
        iss('MEDIA',rel,"README sin licencia/fuente oficial")
    if not re.search(r'blood`?\s+no está instalado|Blood no está instalado|binario de Blood (no está presente|está ausente)|binario `blood` no está|Blood no está presente',readme):
        iss('MEDIA',rel,"README sin nota blood no instalado")
    if '[por verificar]' not in readme: iss('BAJA',rel,"README sin [por verificar]")
    # reevaluar asserts con u64 chequeado + LHS/RHS
    bad=[]
    for idx,a in enumerate(asserts,1):
        try:
            if a[0]=='bin' and a[1]=='==':
                lhs=ev(a[2],{},funcs); rhs=ev(a[3],{},funcs)
                ok=(lhs==rhs)
                if not ok: bad.append(f"assert#{idx} LHS={lhs} != esperado={rhs}")
            else:
                ok=ev(a,{},funcs) is True
                if not ok: bad.append(f"assert#{idx} no-true")
        except Exception as e:
            ok=False; bad.append(f"assert#{idx} error u64/semantica: {e}")
        if ok: assert_ok+=1
        else: assert_bad+=1
    for b in bad: iss('ALTA',rel,b)
    ops=[]
    for n in order: walk_ops(funcs[n]['body'],ops)
    print(f"{rel:38s} name={name:32s} pub={len(pubs)} priv={len(privs)} asserts={len(asserts)} ok={len(asserts)-len(bad)} assert_semi={semi}/{len(assert_lines)} lets={len(let_lines)} ops={dict(collections.Counter(ops))}")
    if let_lines: print(f"    lets: {let_lines}")

print(f"\nTOTAL paquetes={len(pkgdirs)} archivos={tot_files} pub={tot_pub} priv={tot_priv} asserts={tot_asserts} ok={assert_ok} mal={assert_bad}")
print("nombres paquete duplicados:",[n for n,c in collections.Counter(names).items() if c>1])
print("namespaces duplicados:",[n for n,c in collections.Counter(namespaces).items() if c>1])
print("pub fn bare duplicadas entre paquetes:",{n:v for n,v in pubnames.items() if len(v)>1})
print("priv fn bare duplicadas entre paquetes:",{n:len(v) for n,v in privnames.items() if len(v)>1})
print("\nHALLAZGOS mecanicos:")
for sev,pkg,msg in issues: print(f"[{sev}] {pkg}: {msg}")
if not issues: print("(ninguno)")
sys.exit(1 if (issues or assert_bad>0) else 0)
