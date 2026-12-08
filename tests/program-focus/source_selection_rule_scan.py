#!/usr/bin/env python3
"""Reproducible lexical census, not a semantic absence proof.
Source excerpts are not republished; locators, matched concepts and hashes only.
"""
from pathlib import Path
import re,json,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2]
PATTERNS={
 'boundary_preparation':r'\bboundar\w*|\bfall[ -]?off\b|\basymptot\w*|\bdecay\w*|\bcompact(?:ly)? support\w*|\binitial\b|\bprepar\w*|\bretard\w*|\badvanc\w*',
 'state_positive':r'\bpositiv\w*|\benergy\b|\bvacuum\b|\bground state\b|\bstate[s]?\b|\bspectr\w*|\badmiss\w*',
 'adjoint_domain':r'\badjoint\b|\bhermit\w*|\breality\b|\binvolution\w*|\bindependent\b|\bHilbert\b|\bKrein\b|\bunitar\w*|\bfunction spaces?\b|\bSobolev\b|\bsquare.integrab\w*|\bdomain\w*',
 'observer_split':r'\bobserv\w*|\bpolariz\w*|\bLagrangian subspace\b|\bsplit\w*|\bsection\w*|\bpull.?back\b'}

def scan(txt,is_pdf=False):
 out=[];page=1;timestamp=None;equations={};headings=[]
 for line_no,line in enumerate(txt.splitlines(),1):
  page+=line.count('\f')
  ts=re.search(r'\b\d{1,2}:\d{2}:\d{2}\b',line)
  if ts:timestamp=ts.group(0)
  groups={k:sorted(set(m.group(0).lower()for m in re.finditer(v,line,re.I)))for k,v in PATTERNS.items()}
  groups={k:v for k,v in groups.items()if v}
  if groups:out.append({'line':line_no,**({'page':page}if is_pdf else {}),**({'timestamp':timestamp}if timestamp else {}),'concepts':groups})
  if is_pdf:
   for eq in re.findall(r'\((\d+\.\d+)\)',line):equations.setdefault(eq,[]).append({'page':page,'line':line_no})
   if re.match(r'^\s*\d+(?:\.\d+)*\s+[A-Z]',line):headings.append({'page':page,'line':line_no,'label':line.strip()[:170]})
 return out,equations,headings

def run(draft_pdf,draft_text):
 files=[];allhits=[]
 source_paths=list((ROOT/'lab/sources').rglob('*'))+[ROOT/'papers/drafts/Transcript into the impossible.md',ROOT/'lab/literature/weinstein-ucsd-2025-04-transcript.md']
 for p in sorted(source_paths):
  if not p.is_file()or p.suffix not in {'.md','.yaml'}:continue
  rel=str(p.relative_to(ROOT));txt=p.read_text();hits,_,_=scan(txt)
  kind='transcript (speaker/provenance must be checked)'if '/transcripts/'in rel else 'register'if p.suffix=='.yaml'else 'source extraction, custody or commentary; not automatically primary'
  files.append({'file':rel,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'line_count':len(txt.splitlines()),'kind':kind,'lexical_hit_count':len(hits)})
  allhits.extend({'file':rel,**h}for h in hits)
 pdfhash=hashlib.sha256(draft_pdf.read_bytes()).hexdigest();txt=draft_text.read_text();hits,eqs,headings=scan(txt,True)
 # splitlines removes form-feed; use explicit page chunks to fix exact PDF page locators.
 hits=[];eqs={};headings=[];offset=0
 pages=txt.split('\f');pages=pages[:-1]if not pages[-1].strip()else pages
 for page,chunk in enumerate(pages,1):
  hh,ee,ss=scan(chunk,True)
  for h in hh:h.update(page=page,line_in_page=h.pop('line'))
  hits+=hh
  for eq,loci in ee.items():
   eqs.setdefault(eq,[]).extend({'page':page,'line_in_page':v['line']}for v in loci)
  headings.extend({'label':h['label'],'page':page,'line_in_page':h['line']}for h in ss);offset+=len(chunk.splitlines())+1
 allhits.extend({'file':'official-draft-2021',**h}for h in hits)
 return {'schema':'source-rule-search-v1','status':'LEXICAL_CENSUS_NOT_SEMANTIC_VERDICT','repository_source_files':files,'official_draft':{'url':'https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf','sha256':pdfhash,'text_sha256':hashlib.sha256(draft_text.read_bytes()).hexdigest(),'pages':len(pages),'equation_number_occurrences':eqs,'section_heading_candidates':headings},'patterns':PATTERNS,'hits':allhits,'limits':['Every hit is indexed; hits are not automatically statements of a rule.','All lab/sources text and both owned UCSD transcript copies scanned; transcripts are not freshly audio-verified.','Untranscribed indexed media not searched at audio level.','Equation-number occurrences include cross-references; semantic inventory is in report.','PDF layout extraction and page render review are separate.'],'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--draft-pdf',type=Path,required=True);p.add_argument('--draft-text',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();d=run(a.draft_pdf,a.draft_text);a.output.write_text(json.dumps(d,indent=2)+'\n');print(json.dumps({'files':len(d['repository_source_files']),'hits':len(d['hits']),'draft_pages':d['official_draft']['pages'],'equation_ids':len(d['official_draft']['equation_number_occurrences']),'draft_hash':d['official_draft']['sha256']}))
