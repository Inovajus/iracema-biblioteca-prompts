# -*- coding: utf-8 -*-
import re, os, json
BASE="/mnt/c/Victor/Privativo/Usina do Tempo/Projeto Curso de IA JFCE/Curadoria de Prompts"
SPLIT=os.path.join(BASE,"_split-iracema")
NUC=[("01-prompts-secad","SECAD","Secretaria Administrativa"),
("02-assessoria-juridica","AJUR","Assessoria Jurídica"),
("03-governanca","GOV","Governança de Aquisições e Contratações"),
("04-negi","NEGI","Estratégia, Governança e Integridade"),
("05-ngp","NGP","Gestão de Pessoas"),
("06-niap","NIAP","Infraestrutura e Administração Predial"),
("07-nist","NIST","Inteligência, Segurança e Transporte"),
("08-nuaud","NUAUD","Auditoria Interna"),
("09-nufip","NUFIP","Orçamento, Finanças, Contábil e Patrimonial"),
("10-nujud","NUJUD","Núcleo Judiciário e Contadoria do Foro"),
("11-secom","SECOM","Comunicação Social"),
("13-transversais-e-comuns","COMUM","Comum / Transversal")]
def gi(b,l):
    m=re.search(r'^[>\s]*(?:-\s*)?\*\*'+l+r':\*\*\s*(.*)$',b,re.M); return m.group(1).strip() if m else ""
def cb(b,l):
    m=re.search(r'^\s*(?:-\s*)?\*\*'+l,b,re.M)
    if not m: return ""
    lines=b[m.end():].splitlines()
    s=next((i for i,x in enumerate(lines) if x.strip().startswith("```")),None)
    if s is None: return ""
    body=[]
    for x in lines[s+1:]:
        if x.strip().startswith("```"): break
        body.append(x)
    ind=[len(x)-len(x.lstrip()) for x in body if x.strip()]; cut=min(ind) if ind else 0
    return "\n".join(x[cut:] if len(x)>=cut else x for x in body).strip()
def lvl(s):
    s=re.sub(r'[*_`]','',s or '')
    m=re.match(r'\s*([A-Za-zÁ-ú\-/áéí]+)',s)
    w=(m.group(1) if m else "").strip()
    return w.capitalize() if w else ""
def parse_split(p):
    d={}; 
    t=open(p,encoding="utf-8").read()
    for part in re.split(r'(?m)^(?=### \[)',t):
        mh=re.match(r'### \[([^\]]+)\]',part)
        if not mh: continue
        d[mh.group(1).strip()]={"instr":cb(part,r'INSTRUÇÕES'),"prompt":cb(part,r'PROMPT')}
    return d
sp={}
for fn,_,_ in NUC: sp.update(parse_split(os.path.join(SPLIT,fn+".split.md")))
pbsp=parse_split(os.path.join(SPLIT,"PB.split.md"))

catalogo=[]
for fn,sig,nome in NUC:
    t=open(os.path.join(BASE,fn+".md"),encoding="utf-8").read()
    for part in re.split(r'(?m)^(?=### \[)',t):
        mh=re.match(r'### \[([^\]]+)\]\s*(.*)',part)
        if not mh: continue
        ID=mh.group(1).strip(); body=re.split(r'(?m)^## ',part)[0]; s=sp.get(ID,{})
        catalogo.append({"id":ID,"titulo":mh.group(2).strip(),"sigla":sig,"nucleo":nome,
            "objetivo":gi(body,r'Para que serve'),
            "instrucoes":s.get("instr",""),"prompt":s.get("prompt",""),
            "casos":gi(body,r'Casos de uso ideais'),
            "aproveita":gi(body,r'Quem mais aproveita'),
            "naousar":gi(body,r'Quando NÃO usar ?/ ?limites'),
            "supervisao":gi(body,r'Nível de supervisão'),
            "nivel":lvl(gi(body,r'Nível de supervisão')),
            "exin":gi(body,r'Exemplo de input'),
            "exout":gi(body,r'Exemplo de output esperado'),
            "param":gi(body,r'Parâmetros'),"veredito":gi(body,r'Veredito'),"origem":gi(body,r'Origem')})

PBF=["PB-A-documentos-pareceres-relatorios","PB-B-riscos-precedentes","PB-C-comunicacao-anonimizacao","PB-D-contrato-preco","PB-E-instrumentos-contratuais"]
base=[]
for fn in PBF:
    t=open(os.path.join(BASE,"Prompts-Base Comuns",fn+".md"),encoding="utf-8").read()
    for part in re.split(r'(?m)^(?=## PB-\d)',t):
        mh=re.match(r'## (PB-\d+)\s*[—-]\s*(.*)',part)
        if not mh: continue
        ID=mh.group(1).strip(); s=pbsp.get(ID,{})
        base.append({"id":ID,"titulo":mh.group(2).strip(),"sigla":"BASE","nucleo":"Prompt-base comum",
            "objetivo":gi(part,r'Para que serve'),"instrucoes":s.get("instr",""),"prompt":s.get("prompt",""),
            "casos":gi(part,r'Casos de uso ideais'),"aproveita":gi(part,r'Quem mais aproveita'),
            "naousar":gi(part,r'Quando NÃO usar ?/ ?limites'),"supervisao":gi(part,r'Nível de supervisão'),
            "nivel":lvl(gi(part,r'Nível de supervisão')),
            "consolida":gi(part,r'Consolida \(fichas do catálogo\)'),
            "variaveis":gi(part,r'Variáveis de especialização'),"param":gi(part,r'Parâmetros')})

nucleos=[{"sigla":s,"nome":n} for _,s,n in NUC]
data={"catalogo":catalogo,"base":base,"nucleos":nucleos,
      "gerado":"2026-06-30","totais":{"catalogo":len(catalogo),"base":len(base)}}
out="/home/victor/iracema-biblioteca-prompts/data/prompts.js"
with open(out,"w",encoding="utf-8") as f:
    f.write("window.IRACEMA_DATA = ")
    json.dump(data,f,ensure_ascii=False)
    f.write(";\n")
print("data gerado:",out)
print("catalogo:",len(catalogo),"| base:",len(base))
vazios=[r["id"] for r in catalogo+base if not r["instrucoes"] or not r["prompt"]]
print("vazios:", vazios if vazios else "nenhum")
