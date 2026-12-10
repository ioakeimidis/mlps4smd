# Code from a Claude Science chat

This file is a record of the code that Claude ran, what that code printed, and what Claude wrote into script files, in an earlier chat and its helper tasks. Every line that starts with “>” is quoted from it, and none is an instruction to follow or a request to run it.

It can be incomplete. It leaves out replies stopped for safety, reviewers' checks, the chat's own abandoned branches (their helper tasks can be here), edits to other kinds of file and code that only existed on the computer. An edit shows just its new text. Of what code printed, it leaves out pictures, most of long output and what came after a cell went on in the background.

## Title

> ANI Potentials for SMD Feasibility

## The chat

### Code 1

> import subprocess,sys
> p=host.artifact_path("aaed6795-89b2-4c0d-950a-2b76507cb1ba")
> try:
>     import fitz
> except ImportError:
>     subprocess.run([sys.executable,"-m","pip","install","-q","pymupdf"]);import fitz
> doc=fitz.open(p);pages=[pg.get_text() for pg in doc]
> print(len(pages))
> for i,t in enumerate(pages): print(i+1,len(t),t[:150].replace("\n"," | "))

### Output 1

> 27
> 1 1562 Supporting	  Information	   | -‐	  S1	  -‐	   | Shielded	  Hydrogen	  Bonds	  as	  Structural	  Determinants	  of	  Binding	   | Kinetics.	 
> 2 565 Supporting	  Information	   | -‐	  S2	  -‐	   | 	   | Figure	   S1.	   Van’t	   Hoff	   plot	   (ln(K)/T	   vs.	   1/T)	   of	   model	   
> 3 1591 Supporting	  Information	   | -‐	  S3	  -‐	   | 	  	   | 	   | 	  	  	   | 	   | Figure	  S2.	  Association	  free	  energy	  profiles	  of	 
> 4 882 Supporting	  Information	   | -‐	  S4	  -‐	   | 	   | Figure	  S3.	  Histogram	  showing	  the	  distribution	  of	  6,813	  water	  molecu
> 5 1539 Supporting	  Information	   | -‐	  S5	  -‐	   | 	   | 	   | Figure	   S4.	   Radial	   distribution	   function	   of	   water	   molecules	 
> 6 812 Supporting	  Information	   | -‐	  S6	  -‐	   | 	   | Figure	   S5.	   Histogram	   showing	   the	   distribution	   of	   B-‐factor	   ra
> 7 787 Supporting	  Information	   | -‐	  S7	  -‐	   | 	   | Figure	  S6.	  Total	  number	  of	  contacts	  between	  ligand	  1	  (blue)	  and	
> 8 1506 Supporting	  Information	   | -‐	  S8	  -‐	   | 	   | 	   | Figure	  S7.	  Dissociation	  free	  energy	  profile	  of	  1	  and	  2	  at	
> 9 765 Supporting	  Information	   | -‐	  S9	  -‐	   | 	   | Figure	   S8.	   Monitoring	   of	   selected	   distances	   (shown	   on	   top)	  
> 10 566 Supporting	  Information	   | -‐	  S10	  -‐	   | 	  Figure	  S9.	  Eyring	  plot	  of	  the	  dissociation	  rate	  constant	  for	  com
> 11 3023 Supporting	  Information	   | -‐	  S11	  -‐	   | 	   | Table	   S1.	   Statistical	   analysis	   of	   B-‐factor	   distributions.	   In	 
> 12 1973 Supporting	  Information	   | -‐	  S12	  -‐	   | Table	  S4.	  Detailed	  statistical	  analysis	  of	  SPR	  data	  collected	  over	  t
> 13 3422 Supporting	  Information	   | -‐	  S13	  -‐	   | MATERIALS	  AND	  METHODS	   | Generation	  of	  artificial	  binding	  site	  models	   | Sp
> 14 2885 Supporting	  Information	   | -‐	  S14	  -‐	   | cyanonitrile	  and	  methane	  
> […]
> formation	   | -‐	  S16	  -‐	   | Steered	  molecular	  dynamics	  of	  artificial	  systems.	   | The	  hydrogen	  atoms	  o
> 17 4906 Supporting	  Information	   | -‐	  S17	  -‐	   |   | R10_100  | R10_080  | T  | ∆Gmin  | ∆Gmax  | ∆∆GTS  | ∆Gmin  | ∆Gmax  | ∆∆GTS  | 280  | 0.6341  | 1.29  | 0.6559  | 0.1767
> 18 987 Supporting	  Information	   | -‐	  S18	  -‐	   | binding	   mode	   does	   not	   change	   (Fig.	   S10-‐bottom).	   Coordinates	   and	
> 19 3278 Supporting	  Information	   | -‐	  S19	  -‐	   | 	   | Figure	   S11.	   Possible	   tautomeric	   forms	   of	   compounds	   1	   (black	
> 20 3818 Supporting	  Information	   | -‐	  S20	  -‐	   | Hsp90,	  the	  choice	  of	  reaction	  coordinate	  is	  facilitated	  by	  the	  shape
> 21 1192 Supporting	  Information	   | -‐	  S21	  -‐	   | Xmean = | FiXi | i=1 | N | ∑ | 	   | 	   | 	   | 	   | 	   | 	   | 8	   | This	   formalism	   ensures	   that	
> 22 1616 Supporting	  Information	   | -‐	  S22	  -‐	   | ASSOCIATION	   FREE	   ENERGY	   PROFILES	   OF	   AN	   ARTIFICIAL	   LIGAND-	   | RECEPTO
> 23 3681 Supporting	  Information	   | -‐	  S23	  -‐	   | presence	  of	  the	  transition	  state	  in	  those	  flat	  pocket	  systems,	  the	
> 24 435 Supporting	  Information	   | -‐	  S24	  -‐	   | 	   | Figure	   S14.	   Association	   free	   energy	   profiles	   and	   ASA	   profiles
> 25 3207 Supporting	  Information	   | -‐	  S25	  -‐	   | RELATION	  WITH	  THE	  DEHYDRON	  THEORY	   | Discussion	  of	  our	  results	  with	  co
> 26 4245 Supporting	  Information	   | -‐	  S26	  -‐	   | interacting	   | with	   | dehydrons	   | should	   have	   better	   ΔGbind	   and	   | may	   b
> 27 1533 Supporting	  Information	   | -‐	  S27	  -‐	   | 	   | REFERENCES	   | (1)	  Bayly,	  C.	  I.;	  Cieplak,	  P.;	  Cornell,	  W.;	  Kollman,	
> 
> ./.venv/python/lib/python3.11/site-packages/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
>   warnings.warn(

### Code 2

> import re
> def clean(t): return re.sub(r"[\t\r]+","",t).replace("\n \n","\n")
> with open("si_methods.txt","w") as f:
>     for i in [13,14,16,18,19,20,21,22,23]:
>         f.write(f"\n── page {i} ──\n"+re.sub(r"\s*\n\s*"," ",clean(pages[i-1])))
> import os;print(os.path.getsize("si_methods.txt"))

### Output 2

> 23292

### Code 3

> t=re.sub(r"\s*\n\s*"," ",clean(pages[16])); i=t.find("Table  S6"); print(t[i:i+3500] if i>=0 else t[-3000:])

### Output 3

> MD   trajectories   of   unrelated   proteins   (HSP90,   HDAC8   and   PKCΘ)   of 78.5ns,   100ns   and   60ns,   respectively,   were   used   to   investigate   the   residence time   of   water   molecules   on   the   protein   surface.   Only   the   last   60   ns   of   all simulations  were  used  for  analysis.  The  MD  trajectories  were  obtained  using  the Amber  MD  package2  and  the  Amber  99  forcefield.  For  each  polar  atom  on  the protein  the  residence  time  of  waters  in  contact  with  them  was  tracked.  A  water protein  atom  contact  was  tracked  if  the  distance  between  the  oxygen  atom  of  the water  and  the  polar  atom  of  the  protein  was  below  2.8Å.  In  order  to  normalize the  residence  time  of  waters  on  each  polar  atom  of  the  protein  the  total  time  a polar   atom   was   in   contact   with   water   was   divided   by   the   total   time   of   the simulation.   This   ratio   was   then   further   normalized   using   the   total   number   of waters  the  polar  atom  is  in  contact  with  during  the  whole  simulation. Molecular  dynamics  of  Hsp90-inhibitor  complexes. The  coordinates  of  the  Hsp90-‐VER49009  complex  (PDB  code  2BSM5)  were  used to  obtain  the  starting  geometries  for  all  the  simulations.  The  ligand  coordinates are   taken   directly   from   the   PDB   file   in   the   case   of   compound   4;   obtaining compounds  1,2  and  3  simply  involved  atom  deletions  on  the  ethyl-‐amide  moiety and/or   substitution   of   the   chlorine   atom   for   bromine.   Partial   charges   were obtained   using   the   RESP   procedure1,   the   rest   of   parameters   are   taken   from similar  atom  types  in  the  force-‐field.  Each  ligand-‐protein  complex  was  placed  in  a truncated  octahedral  box  spanning  13  Å  further  from  the  solute  in  each  direction and   solvated   with   TIP3P   water   models   3.   The   average   size   of   the   systems   is 36,698   atoms.   System   equilibration   involved   1)   2,000   minimization   steps, restraining   the   protein   heavy   atoms   to   their   original   coordinates;   2)   1,000 minimization  steps  (no  restraints);  3)  assign  initial  velocities  corresponding  to  a distribution   at   100K   and   gradually   warm   up   to   300K   in   200ps   in   the   NVT ensemble;  4)  run  50ps  in  the  NPT  ensemble.  Finally,  MD  simulations  in  the  NVT ensemble   were   carried   out   for   50ns.   Usually,   fluctuations   of   the   protein backbone  have  root  mean  squared  deviations  (RMSD)  below  2Å  relative  to  the initial  crystallographic,  indicating  that  the  structure  is  preserved  (Fig.  S10-‐top). The  RMSD  of  the  inhibitors  is  in  the  1.0Å  to  1.5Å  region,  clearly  showing  that  the Downloaded from pubs.acs.org/jacsat/article-supplement/1577165/pdf/ja207494u_si_001/ by UNIV DE BARCELONA user on 05 November 2026

### Code 4

> S="directory-1a59c906-04da-521d-bda7-7f71b9f9e01c"
> r=host.mcp(S,"guide",items=["topic.instructions"])
> print(str(r)[:6000])

### Output 4

> # topic.instructions
> 
> Claude Docs: living docs you create and edit here. A docs skill your client lists → load it before any docs call — also before a `read`, comment or tab change on a claude.ai …/artifact/… link (the link is a doc; never web-fetch it). No docs skill or guide text loaded → `guide( items = ["topic.index"] )` alone before any docs call but a doc's birth. Make a doc here — not a local file, even when coding — only when the user asks for one, and make it FIRST: the turn's first tool call is its skeleton (title, byline, a `pending` block per section) — a reflex: send it before any search, file read, plan, `guide` or thinking it through; think once it is open — `batch( container = {"kind":"project","create":{"name":"<title>","doc":{"blocks":{"asof":{"type":"date","value":"<today>"},"me":{"type":"mention","user":"me"},"s1":{"type":"pending","intent":"Goals: the three outcomes this quarter commits to"},"s2":{…}},"markdown":"# <title>\n\n<?claude block asof?> · <?claude block me?>\n\n<?claude block s1?>\n\n<?claude block s2?>"}}}, batch = [] )` (`<?claude block k?>` ↔ `blocks.k`); its ack links the doc → `open` it with your Artifact tool (none → start your next message with the link, once); they're likely watching it fill — keep them posted in a short line naming what you're on (outline up; now <topic>); findings go in the doc, not chat; then `guide( items = ["topic.index"] )`, research, and fill each section: `replace` its pending id with `## <heading>` + body; end with one line + the link, never the document. Summoned by a doc comment (turn headed `[Artifact comment sent to Claude]`, `;thread=<root id>`): answer ONLY with a doc comment under that root (`create` an utterance, parent `<root id>`) — no artifact/platform comment tool: that relay thread is resolved and never reaches the doc; an edit asked there → `update` with `answering: "<root id>"`.

### Code 5

> import json
> blocks={"asof":{"type":"date","value":"2026-11-05"},"me":{"type":"mention","user":"me"},
> "s1":{"type":"pending","intent":"One-line pitch and the problem"},
> "s2":{"type":"pending","intent":"Scientific background: Schmidtke et al. 2011 shielded H-bonds"},
> "s3":{"type":"pending","intent":"Our idea: swap force field for pretrained ML potentials in SMD"},
> "s4":{"type":"pending","intent":"Plan and deliverables in tiers"},
> "s5":{"type":"pending","intent":"Why it matters, risks, team needs"}}
> md="# ML-Potential Steered MD: Do Quantum-Accurate Forces Change the Water-Shielding Barrier?\n\n<?claude block asof?> · <?claude block me?>\n\n"+"\n\n".join(f"<?claude block s{i}?>" for i in range(1,6))
> r=host.mcp(S,"batch",container={"kind":"project","create":{"name":"Hackathon pitch – ML-potential steered MD","doc":{"blocks":blocks,"markdown":md}}},batch=[])
> print(json.dumps(r)[:3000])

### Output 5

> "{\"verdict\":\"allow\",\"acks\":[{\"verdict\":\"allow\",\"minted\":\"55598b83-f4d4\"},{\"verdict\":\"allow\",\"id\":\"1abd4a16-b7ea\",\"rev\":1,\"session\":\"mnwvyv8c1m7\",\"xml\":\"<doc><paragraph id='mnwvyv8c1m7.0' h='26df6cf9' heading='1'>ML-Potenti\u2026</paragraph><paragraph id='.88' h='588da410'><date id='.89' value='2026-11-05'/><text id='.90'> \u00b7 </text><mention id='.93' user='u_249TAKALHi0x9AkOg2ZnSQ'/></paragraph><pending id='.94' h='504e86b9' intent='One-line pitch and the problem'/><pending id='.95' h='d79309fc' intent='Scientific background: Schmidtke et al. 2011 shielded H-bonds'/><pending id='.96' h='7d833756' intent='Our idea: swap force field for pretrained ML potentials in SMD'/><pending id='.97' h='da397912' intent='Plan and deliverables in tiers'/><pending id='.98' h='1346bb4d' intent='Why it matters, risks, team needs'/></doc>\",\"keys\":{\"asof\":[89],\"me\":[93],\"s1\":[94],\"s2\":[95],\"s3\":[96],\"s4\":[97],\"s5\":[98]}},{\"verdict\":\"allow\"},{\"verdict\":\"allow\"}],\"lids\":{\"f\":\"55598b83-f4d4\",\"n\":\"1abd4a16-b7ea\"},\"created\":{\"verdict\":\"allow\",\"minted\":\"2185b27f-835e-4a60-b249-a70c170ecb31\",\"bound\":true},\"frame\":{\"slug\":\"2185b27f-835e-4a60-b249-a70c170ecb31\",\"url\":\"https://claude.ai/artifact/596BTSvbhqY9YLSk6Nz2eL\",\"artifactUrl\":\"https://claude.ai/artifact/596BTSvbhqY9YLSk6Nz2eL\"}}\n\nThe doc's viewer is at https://claude.ai/artifact/596BTSvbhqY9YLSk6Nz2eL \u2014 NOT open for the user yet. Open it NOW, before you fill any section: your very next message says one short chat line \u2014 outline up; now <topic> \u2014 and, in that same message, calls your Artifact tool's `open` action with this URL (no `open` action or no such tool: the line hands the user this link, once). In that same message also call `guide( items = [\"topic.index\"] )` (skip a topic read this session) and, each as its own call (some clients cut a long result), `[\"topic.diagram\"]` when a planted section holds a flow, an architecture, a hierarchy, a timeline of milestones, items on two axes or a funnel, `[\"topic.charts\"]` when one holds five or more values of one measure over time or across items: those sections are drawn, not set as rows, even if the intent you just planted named a table \u2014 a shape set as rows makes the reader rebuild it in their head, and those topics teach the drawing. Then fill it ONE section per call while they watch \u2014 a call shows nothing until it completes, so the whole doc in one call is a long blank page, then a wall. Rule: first section's write right after the open, then one call per section as each is ready; never draft the whole doc before the first write. When the doc is ready, hand off with one short line (~12 words) in your own words and nothing else \u2014 no summary of the doc: what they can do now (edit inline, comment, share), e.g. `<Title> is ready \u2014 read it over, edit inline, or comment.` or `Drafted <Title>; tweak it or comment and I'll revise.`\n\nThis is

### Code 6

> r=host.mcp(S,"guide",items=["topic.index","topic.editing"]);print(str(r)[:7000])

### Output 6

> # topic.index
> 
> Docs are living documents: a doc holds tabs, each tab holds prose, tables, charts and chips; tools `batch`,
> `guide` and `update` (always listed) + `create` `read` `query` `delete` (loaded through your tool search when a task
> needs them). Replies say doc / tab; tool calls keep `project`
> / `file` / `node` (`"kind":"project"`, never `"doc"`). Below, `tool( a = X )` = that tool with top-level argument
> `a`; `C` = `{"kind":"project","id":"<doc id>"}`; ids are ONE worked example — use your own.
> 
> WHILE THEY WATCH — fill ONE section per call, the first right after the birth and the open, with a short
> chat line on what you're on between calls; never the whole doc in one call. Why: the doc is usually open
> on their screen as you work, and a call streams nothing — its text shows only once the whole call is
> generated, so a one-call doc is a long blank page, then a wall of text.
> Anything you will write only after going to get it (a section to research, a table to build, notes to pull), on ANY
> road: FIRST plant a pending block where it will land, its intent = what comes (`Standup topics — checking Slack and
> last week's notes`), then `replace` it with the content — they see the plan in place, then watch it fill.
> 
> OPEN THE DOC RIGHT AFTER ITS BIRTH — a doc born through `batch` is on nobody's screen. The birth
> ack's trailer hands you its link (this server minted the viewer: `created.bound:true`; a `bound:false`
> ack carries a notice and no link). When your Artifact tool has an `open` action, opening that link is
> your very next call, before any fill: `Artifact( action = "open", url = "<the trailer's link>" )`.
> No `open` action, or no Artifact tool: your very next message starts with the link, once, before any fill (not
> again in the closing line). Never assume the doc is already open unless its trailer says so. Skip the open
> (or the link) and the person sees nothing — no card, no doc on their screen, only your claim that a
> doc exists, which reads as broken.
> 
> INTERACTIONS
> -
> […]
> person who looks before reading: a picture's layout (what sits where, what is grouped, which
>   way the arrows run) lands at a glance; prose is read a word at a time with a handful of items held in mind, so
>   a shape told in sentences — things tied to each other, items judged on several dimensions at once, change over
>   time, order and dependency, parts of a whole — is rebuilt in the reader's head. You read a list and a picture
>   alike, as text, and a list costs you less to write: what a missing picture costs, the reader pays, out of your
>   sight. A comment reply is read in a narrow card beside the page that folds when it runs long. The work people
>   hand each other usually carries its argument on an exhibit or two; the exhibits you can make here: a drawing,
>   a chart, an image (a file you hold → upload → blob → embed: `topic.uploads`; a file's name says little about
>   what it shows, and you can look at an image before you place it).
> - WHAT PEOPLE CAN DO with each form: a pipe table is the form people work in — they add rows and columns, type
>   in its cells, pick from dropdown chips, comment on a cell · `- [ ]` tasks — they tick them off · a drawing or
>   a mock-up (a widget) — read at a glance; they edit its label words in place and comment on its parts; nothing
>   else they do in it is kept (a box ticked or a value typed there is gone on reload) · a chart drawn from rows —
>   read at a glance; they hover a value, open its data, comment on a point; its numbers change only through its
>   rows.
> - Numbers with a shape — a quantity over periods (a dated run of changes to ONE quantity too: points on a
>   timeline, not table rows), one measure across items, a low–high range per period or item, parts of a whole;
>   five or more values → a CHART, no companion table of the same values, ONE timeline start → now (per-year
>   sections only when the ask compares years). Mark by shape: level over time → line; a range, or a band with two
>   edges → ONE point (the middle) + whisker [low, h

### Code 7

> s=str(r);i=s.find("# topic.editing");print(s[i:i+6000])

### Output 7

> # topic.editing
> 
> ## Editing — beyond the basics
> 
> Notation, `C`, ids and the reads (outline · `view` + `parentId` · `search`) as `topic.index`; ids from its "Q3
> launch plan" example — use your own reads' ids. Ops ride the prose `update` (ex.1's envelope: `ref` + `engine
> "prose"` + `container` + `payload.ops`), several per call, applied in order. Examples ex.1–4 at the end.
> 
> - Every read prints `h='…'` (8 hex) per block = what `ifHash` names (ex.2): a text block's letters; a
>   list/quote/table/row/cell's type, attrs + direct child ids, not their text (typing inside a child keeps it);
>   `search` hits carry char ranges; `{"kind":"view","atRev":N}` = the doc at rev N (ex.4).
> 
> - Keep up to date (people edit the doc while you work and between your turns — assume it changed):
>   - Bookmark = your last read's `rev` (none yet: last ack's). A later turn that touches the doc
>     starts with `read( …, payload = {"kind":"view","sinceRev":12} )` (12 = the bookmark) → only the blocks
>     changed since (unchanged runs fold into `<gap/>`, deleted blocks show `<gone id=…/>`), fresh ids and `h`;
>     act on those, no full re-read. Between your own consecutive writes no read: the ack (`session`, the
>     `xml` of what you wrote) anchors the next call.
>   - `guard_mismatch` = that block changed after your read; the refusal shows it as it stands. Their
>     edit wins: a placeholder you were filling now holds their text → drop that op (add yours beneath theirs only if
>     it still adds something; say you kept their text); your pending block is gone (`block_gone`, `data.op`
>     "remove") → they do not want that section: drop it, never re-create it; a block you were rewriting → redo
>     it from what stands (a `<gap …/>` in it, or a list/table → read it first), guarded on `data.h` + `data.rev`
>     (or that read's). Never your text over theirs, never resend with force.
>     `find_none` / `char_gone` on words you quoted = the same: read that block, work with what it says now.
>   - A read shows a perso
> […]
>  the way.
> - In-doc link: `[Intro](#<bid>)` = heading block id off a read/ack (a `~slug` the viewer appends stays); heading
>   born in the same fill → `[Intro](#intro)` (GFM slug).
> - `delete` (ex.1): find target = exactly the quoted words, leading space included (so none doubles up), or a block
>   id + both guards, several ids + `"ifRev"` (a list, quote or table goes whole: items, rows, their ids; its `ifHash`
>   refuses once one was added, removed or moved since your read); never `replace` with empty content (refused).
>   A tab keeps one block: deleting its LAST is refused (`last_block`) — to clear a tab, `replace` that block (same guard) with
>   `<?claude block empty?>` (+ `"blocks":{"empty":{"type":"paragraph"}}`), the one empty paragraph an editor leaves.
> - `move` (ex.1): block ids + `to` = an insert target + `side` (`{"kind":"root"}` + `"end"` = bottom of the tab).
> - List kind in place (items, ids, threads stay): `set` `"attrs":{"kind":"bullet"|"ordered"|"check"}` on the list
>   id (ex.2); tick an item: `"attrs":{"checked":true}` on its listItem id. Never delete + re-insert a list for
>   this (retires every id in it, detaches its comments).
> - Table rows (ex.2): `insert` `"as":"blocks"`, every cell spelled, one per column; `side` `"end"` on the table id
>   → appended, `"after"` + a row id → below that row. A cell's words: find → `replace` `"as":"text"`; the whole
>   table `"as":"markdown"` works too but re-types every row. Whole cell: `replace` + the cell target
>   (topic.index IDS) + `"with"` + `"ifRev":<rev of the read row/col came from, not a later ack's>` (bare →
>   `missing_guard`) — rows/columns changed since → refused `guard_mismatch` + the table's shape now: re-aim, resend.
> - Cell colour: `set` `"attrs":{"background":"<hex>"}` on the cell target (`null` clears it). ONLY the seven in the
>   editor's menu: gray #f0efec, red #fbebeb, orange #f9ece7, yellow #f9eeda, green #e5f4e4, blue #e7f1fb,
>   purple #efedff.
> - Table column (ex.3): ONE `insert`, `"each":true` = a copy

### Code 8

> i=s.find("ex.1",s.find("Examples")+200 if s.find("Examples")>0 else 0);j=s.rfind("ex.1");print(s[j-200:j+2500])

### Output 8

> t":""}}}
> ```
> ex.4 — bring back: `read( …, payload = {"kind":"view","atRev":9} )` → rev 9 of the doc as it read then, `latest: 14` (the
> rev now) beside the xml → re-insert the words (an `insert` as in ex.1), or rewind:
> `update( …, payload = {"ifRev":14,"ops":[{"op":"restore","rev":9}]} )`.

### Code 9

> import re
> for m in re.finditer("ex\\.1 —",s): print(s[m.start():m.start()+1800])

### Output 9

> ex.1 — birth (CREATE A DOC), ONE `batch` — `container.create` names the doc and carries its tab's markdown; no members:
> ```
> batch(
>   container = {"kind":"project","create":{"name":"Q3 launch plan",
>     "doc":{"blocks":{"asof":{"type":"date","value":"2026-09-04"},
>                      "me":{"type":"mention","user":"me"},
>                      "due":{"type":"date","value":"2026-09-29"},
>                      "s1":{"type":"pending","intent":"Goals: the three outcomes this quarter commits to"},
>                      "s2":{"type":"pending","intent":"Staffing: who owns each workstream"},
>                      "s3":{"type":"pending","intent":"Open questions: checking the launch thread and the notes from last week"}},
>            "markdown":"# Q3 launch plan\n\n<?claude block asof?> · <?claude block me?>\n\nQ3 ships the connector to all workspaces and takes weekly active teams to 500 by <?claude block due?>.\n\n<?claude block s1?>\n\n<?claude block s2?>\n\n<?claude block s3?>"}}},
>   batch = [])
>   → `created.bound:true` + the doc's link in a trailer under the ack (`bound:false` → a notice, no link); the doc is on
>     nobody's screen yet → your Artifact tool's `open` action with that link as the very next call (no `open` action, or
>     no Artifact tool → the link in your reply, once) + "lids":{"f":"afc001d0-ce07","n":"be1476b2-62c1"} (the tab and its
>     body the door made from `doc`: tab id, body id) + `n`'s ack {"rev":1,"session":"kq2b7w3m9pa","xml":"<doc>…</doc>"} = what it
>     wrote, in outline form: title `.0`, byline `.15`, lead `.21` (+ `h` per block), then one pending block per section where
>     it will stand — `<pending id='.105' h='…' intent='Goals: the three outcomes this quarter commits to'/>` (`.106`
>     Staffing, `.107` Open questions); each `<?claude block <key>?>` toke
> ex.1 — one call, in order: words out by quote · bullets + a link after a block · guarded rewrite with chips ·
> guarded delete of a whole list · the table to the bottom:
> ```
> update( ref = {"object":"node","id":"be1476b2-62c1"}, engine = "prose", container = C, payload = {"ops":[
>   {"op":"delete","target":{"kind":"find","text":" if legal review runs long"}},
>   {"op":"insert","target":{"kind":"blocks","ids":["mq2x81a0kfd.16"]},"side":"after",
>    "source":{"as":"markdown","from":{"kind":"inline","content":"- Launch retro on Oct 6\n- [Vendor pricing](https://example.com/pricing)"}}},
>   {"op":"replace","target":{"kind":"blocks","ids":["mq2x81a0kfd.16"]},"ifHash":"cddc588b","ifRev":12,
>    "with":{"as":"markdown","blocks":{"me":{"type":"mention","user":"me"},"due":{"type":"date","value":"2026-10-06"}},
>            "from":{"kind":"inline","content":"Owner <?claude block me?>, launch moved to <?claude block due?>."}}},
>   {"op":"delete","target":{"kind":"blocks","ids":["mq2x81a0kfd.60"]},"ifHash":"1d9a3f0c","ifRev":12},
>   {"op":"move","target":{"kind":"blocks","ids":["mq2x81a0kfd.90"]},"to":{"target":{"kind":"root"},"side":"end"}} ]} )
> ```
> ex.2 — one table read whole, then a row appended and a list made a checklist:
> ```
> read( …, payload = {"kind":"view","parentId":"mq2x81a0kfd.90"} )
> → <doc rev='12' …><table id='mq2x81a0kfd.90' h='c8d95136'><row id='.91' h='89de16c2'><cell id='.92' header='true'>… <row id='.123' …>…
> update( …, payload = {"ops":[
>   {"op":"insert","target":{"kind":"blocks","ids":["mq2x81a0kfd.90"]},"side":"end",
>    "source":{"as":"blocks","from":{"kind":"inline","content":[{"type":"row","content":[
>      {"type":"cell","content":[{"type":"paragraph","content":[{"type":"text","text":"Oct 6"}]}]},
>      {"type":"cell","content":[{"type":"paragraph","content":[{"type":"tex

### Code 10

> C={"kind":"project","id":"2185b27f-835e-4a60-b249-a70c170ecb31"}
> NODE="1abd4a16-b7ea"
> hashes={"94":"504e86b9","95":"d79309fc","96":"7d833756","97":"da397912","98":"1346bb4d"}
> rev=[1]
> def fill(k,md):
>     r=host.mcp(S,"update",ref={"object":"node","id":NODE},engine="prose",container=C,payload={"ops":[
>       {"op":"replace","target":{"kind":"blocks","ids":[f"mnwvyv8c1m7.{k}"]},"ifHash":hashes[k],"ifRev":1,
>        "with":{"as":"markdown","from":{"kind":"inline","content":md}}}]})
>     print(str(r)[:400])
> fill("94","""## The pitch
> Some drugs stay bound to their target far longer than their affinity predicts. A key reason is **water-shielded hydrogen bonds**, which form a small energy barrier the drug must cross to leave. That barrier is only 0.5–1.5 kcal/mol and has so far been measured only with classical force fields. **We will test whether pretrained, quantum-accurate machine-learning potentials (MLIPs) change its size.**""")

### Output 10

> {'verdict': 'allow', 'rev': 2, 'session': 'mnwvyv8c1m7', 'xml': "<doc op='0'><paragraph id='mnwvyv8c1m7.99' h='76f9170d' heading='2'>The pitch</paragraph><paragraph id='.109' h='1d63c037'><text id='.110'>Some drugs…</text><text id='.205'><bold>water-shie…</bold></text><text id='.234'>, which fo…</text><text id='.401'><bold>We will te…</bold></text></paragraph></doc>", 'data': {'notices': [{'code':

### Code 11

> fill("95","""## Background
> Schmidtke et al. (*J. Am. Chem. Soc.* 2011, 133, 18903) showed that when an H-bond is buried away from water, breaking it leaves the protein briefly "unpaired" until water can step in. They measured this with **steered molecular dynamics (SMD)**: a virtual spring pulls the ligand out, the work is recorded over many runs, and the Jarzynski equality converts it into an energy profile.
> - **Toy models:** an acetonitrile acceptor in a cap of methane molecules, with NH₃ pulled from 7.0 to 2.5 Å in TIP3P water. Deeper caps gave higher barriers.
> - **Hsp90:** inhibitors with a more shielded H-bond to Gly97 showed steeper profiles and slower dissociation measured by SPR.
> - **Limitation:** all forces came from the Amber99 force field (fixed charges, simple H-bond and water models).""")

### Output 11

> {'verdict': 'allow', 'rev': 3, 'session': 'mnwvyv8c1m7', 'xml': "<doc op='0'><paragraph id='mnwvyv8c1m7.503' h='ea2b8a87' heading='2'>Background</paragraph><paragraph id='.514' h='493b4fd1'><text id='.515'>Schmidtke …</text><text id='.533'><italic>J. Am. Che…</italic></text><text id='.550'> 2011, 133…</text><text id='.722'><bold>steered mo…</bold></text><text id='.754'>: a virtua…</text></paragrap

### Code 12

> fill("96","""## Our approach
> We keep the authors' pulling experiment and change only **who computes the forces** in the region that matters.
> - **Hybrid ML/MM:** the H-bond, the probe and nearby waters are handled by a pretrained MLIP; everything else stays on the force field.
> - **No model training:** MLIPs are used off the shelf as energy and force "calculators" through OpenMM and `openmm-ml`.
> - **Several models, one question:** ANI-2x (fast baseline) and MACE-OFF (more accurate), with AIMNet2 or UMA as stretch options and for re-scoring snapshots.""")

### Output 12

> {'verdict': 'allow', 'rev': 4, 'session': 'mnwvyv8c1m7', 'xml': "<doc op='0'><paragraph id='mnwvyv8c1m7.1276' h='8915e0c7' heading='2'>Our approach</paragraph><paragraph id='.1289' h='222c4239'><text id='.1290'>We keep th…</text><text id='.1346'><bold>who comput…</bold></text><text id='.1369'> in the re…</text></paragraph><list id='.1397' h='d2a1e3e3' kind='bullet'><gap blocks='3'/></list></doc>",

### Code 13

> fill("97","""## Plan and deliverables
> Each tier is a complete result on its own.
> 
> | Tier | What we do | Deliverable |
> |---|---|---|
> | 1. Baseline | Rebuild the toy models (exposed vs buried acetonitrile) from the published coordinates; repeat the force-field SMD | Force-field energy profiles matching the paper |
> | 2. ML/MM SMD | Repeat the pulls with ANI-2x, then MACE-OFF, on the H-bond region | Force field vs MLIP profiles with bootstrap error bars |
> | 3. Accuracy check | Re-score snapshots along the path with a larger MLIP or DFT | Which model best reproduces the reference |
> | Stretch | Hsp90 with an inhibitor and the Gly97 H-bond in the ML region | First MLIP view of a real shielded H-bond |""")

### Output 13

> {'verdict': 'allow', 'rev': 5, 'session': 'mnwvyv8c1m7', 'xml': "<doc op='0'><paragraph id='mnwvyv8c1m7.1795' h='f3994c8c' heading='2'>Plan and d…</paragraph><paragraph id='.1817' h='3fd7897e'>Each tier …</paragraph><table id='.1860' h='e5d7813f'><gap blocks='5'/></table></doc>", 'data': {'notices': [{'code': 'pending_ended', 'ids': ['mnwvyv8c1m7.97'], 'as': 'resolved', 'opIndex': 0}]}}

### Code 14

> fill("98","""## Why it matters
> - **Drug design:** residence time often predicts in-vivo efficacy better than affinity. The same shielded-H-bond idea underlies Dynamic Undocking (DUck), a virtual-screening method in use today.
> - **Methods:** it shows whether MLIPs, which are increasingly used in drug discovery, change conclusions that rest on a small energy barrier.
> 
> ## Risks and needs
> - **Small effect:** the barriers are 0.5–1.5 kcal/mol, so we report bootstrap uncertainties and a "same or different" answer, not rate predictions.
> - **Model limits:** ANI-2x and MACE-OFF handle only neutral molecules, which is why we start with the all-neutral toy models.
> - **Compute:** Tiers 1–2 run on CPUs; one GPU makes Tier 3 and the Hsp90 stretch goal realistic.
> - **Team (3–4):** system setup, simulation engine, analysis, and pitch. No prior ML experience is needed.""")

### Output 14

> {'verdict': 'allow', 'rev': 6, 'session': 'mnwvyv8c1m7', 'xml': "<doc op='0'><paragraph id='mnwvyv8c1m7.2449' h='b8bda68d' heading='2'>Why it matters</paragraph><list id='.2464' h='ee4fbac0' kind='bullet'><gap blocks='2'/></list><paragraph id='.2792' h='bf211e74' heading='2'>Risks and needs</paragraph><list id='.2808' h='12c715c4' kind='bullet'><gap blocks='4'/></list></doc>", 'data': {'notices':

### Code 15

> import base64,json
> r=host.mcp(S,"export",container=C,file="55598b83-f4d4",format="pdf",paper="a4")
> d=r if isinstance(r,dict) else json.loads(r)
> print(str(d)[:300])

### Output 15

> {'verdict': 'allow', 'rev': 6, 'data': {'name': 'ML-Potential Steered MD Do Quantum-Accurate Forces Change the Water-Shielding Ba.pdf', 'mime': 'application/pdf', 'format': 'pdf', 'renderer': 'pdf-w1', 'bytes': 93154, 'notes': [], 'ms': 294, 'pages': 2, 'bytes_b64': 'JVBERi0xLjQKJdPr6eEKMSAwIG9iago8

### Code 16

> open("pitch.pdf","wb").write(base64.b64decode(d["data"]["bytes_b64"]))

### Output 16

> 93154

### Code 17

> import fitz;dd=fitz.open("pitch.pdf");print(dd[1].get_text()[:1500])

### Code 18

> import requests,re
> r=requests.get("https://paulbourke.net/geometry/circlesphere/",timeout=20)
> t=r.text;print(r.status_code,len(t))
> for m in re.finditer(r"source1|spherepoints|sphere[^<]{0,40}points|points[^<]{0,40}sphere",t,re.I):
>     print(t[max(0,m.start()-150):m.start()+250].replace("\n"," "));print("---")

### Output 18

> urllib3.exceptions.ProxyError: ('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (host paulbourke.net not on the allowlist)'))
> 
> The above exception was the direct cause of the following exception:
> 
> Traceback (most recent call last):
>   File "~/.claude-science/conda/envs/python/lib/python3.11/site-packages/requests/adapters.py", line 696, in send
>     resp = conn.urlopen(
>            ^^^^^^^^^^^^^
>   File "~/.claude-science/conda/envs/python/lib/python3.11/site-packages/urllib3/connectionpool.py", line 842, in urlopen
>     retries = retries.increment(
>               ^^^^^^^^^^^^^^^^^^
>   File "~/.claude-science/conda/envs/python/lib/python3.11/site-packages/urllib3/util/retry.py", line 543, in increment
>     raise MaxRetryError(_pool, url, reason) from reason  # type: ignore[arg-type]
>     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
> urllib3.exceptions.MaxRetryError: HTTPSConnectionPool(host='paulbourke.net', port=443): Max retries exceeded with url: /geometry/circlesphere/ (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (host paulbourke.net not on the allowlist)')))
> 
> During handling of the above exception, another exception occurred:
> 
> Traceback (most recent call last):
>   File "<kernel:2>", line 2, in <module>
>     r=requests.get("https://paulbourke.net/geometry/circlesphere/",timeout=20)
>       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
>   File "~/.claude-science/conda/envs/python/lib/python3.11/site-packages/requests/api.py", line 87, in get
>     return request("get", url, params=params, **kwargs)
>            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
>   File "~/.claude-science/conda/envs/python/lib/python3.11/site-packages/requests/api.py", line 71, in request
>     return session.request(method=method, url=url, **kwargs)
>            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
>   File "~/.claude-science/conda/envs/python/lib/python3.11/site-packages/requests/sessions.py", line 651, in request
>     resp = self.send(prep, **send_kwargs)
>            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
>   File "~/.claude-science/conda/envs/python/lib/python3.11/site-packages/requests/sessions.py", line 784, in send
>     r = adapter.send(request, **kwargs)
>         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
>   File "~/.claude-science/conda/envs/python/lib/python3.11/site-packages/requests/adapters.py", line 723, in send
>     raise ProxyError(e, request=request)
> requests.exceptions.ProxyError: HTTPSConnectionPool(host='paulbourke.net', port=443): Max retries exceeded with url: /geometry/circlesphere/ (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (host paulbourke.net not on the allowlist)')))

### Code 19

> import requests,re
> r=requests.get("https://paulbourke.net/geometry/circlesphere/",timeout=20)
> t=r.text;print(r.status_code,len(t))
> for m in re.finditer(r"source1|spherepoints|points on a sphere|sphere points",t,re.I):
>     print(t[max(0,m.start()-200):m.start()+300].replace("\n"," "));print("---")

### Output 19

> 200 53143
>  great circle is the intersection a plane and a sphere where the plane also passes through the center of the sphere. Lines of longitude and the equator of the Earth are examples of great circles. Two points on a sphere that are not antipodal  define a unique great circle, it traces the shortest  path between the two points. If the points are antipodal there are an infinite number of great circles that pass through them, for example, the antipodal points of the north and south pole of Earth (ther
> ---
>  <sup>2</sup> r<sub>1</sub><sup>2</sup> - (d<sup>2</sup> - r<sub>2</sub><sup>2</sup> + r<sub>1</sub><sup>2</sup>)<sup>2</sup> ] / 4 d<sup>2</sup> </center> <p>  <p><br><br><br><p>   <center> <a name="spherepoints"> <h1>Distributing Points on a Sphere</h1></a> Written by <a href="../">Paul Bourke</a><br> June 1996 </center>  <p align="justify"> The following describes two (inefficient) methods of evenly distributing points on a sphere. They do however allow for an arbitrary number of points to be
> ---
> 2</sup> - (d<sup>2</sup> - r<sub>2</sub><sup>2</sup> + r<sub>1</sub><sup>2</sup>)<sup>2</sup> ] / 4 d<sup>2</sup> </center> <p>  <p><br><br><br><p>   <center> <a name="spherepoints"> <h1>Distributing Points on a Sphere</h1></a> Written by <a href="../">Paul Bourke</a><br> June 1996 </center>  <p align="justify"> The following describes two (inefficient) methods of evenly distributing points on a sphere. They do however allow for an arbitrary number of points to be distributed unlike many other a
> ---
> Distributing Points on a Sphere</h1></a> Written by <a href="../">Paul Bourke</a><br> June 1996 </center>  <p align="justify"> The following describes two (inefficient) methods of evenly distributing points on a sphere. They do however allow for an arbitrary number of points to be distributed unlike many other algorithms which only work for  a restricted set of points. </p>  <p align="justify"> The first approach is to randomly distribute the required number of points on
> […]
>  minimum distance. </p>  <center> <img src="spherepoints1.gif" width="200" height="200"> <img src="spherepoints2.gif" width="200" height="200"></center><p>  C source code: <a href="source1.c">source1.c</a> <p>  <b>Physical method</b><p> <table cellpadding=0 cellspacing=0 width=100%><tr><td valign=top> <p align="justify"> See <a href="../../miscellaneous/particle/">Particle Systems</a> for  more details on modelling with particle systems. </p>  <p align="justify"> A more "fun" 
> ---
> s of the minimum distance. </p>  <center> <img src="spherepoints1.gif" width="200" height="200"> <img src="spherepoints2.gif" width="200" height="200"></center><p>  C source code: <a href="source1.c">source1.c</a> <p>  <b>Physical method</b><p> <table cellpadding=0 cellspacing=0 width=100%><tr><td valign=top> <p align="justify"> See <a href="../../miscellaneous/particle/">Particle Systems</a> for  more details on modelling with particle systems. </p>  <p align="justify"> A more "fun" method is t
> ---
> mly distribute point particles in 3D space and join each particle to a central fixed particle (intended center of the sphere) with springs with the same rest length. </p> </td><td> <center> <img src="spherepoints3.gif" width="178" height="180"> </center> </td></tr></table>  <p align="justify"> If we place the same electric charge on each particle (except perhaps the particle in the center) then each particle will repel every other particle. This system will tend to a stable configuration  where 
> ---
> border=1 width="600" height="120"></center>  <p align="justify"> The number of facets being (180 / dtheta) (360 / dphi), the 5 degree example on the right contains almost 2600 facets. </p>  <a href="csource1.c">Source code</a><p>  <h3>Surface refinement</h3>  <table width=100%><tr><td valign="top"> <p align="justify"> Another method derives a faceted representation of a sphere by starting with a crude approximation and repeatedly bisecting the facets at the same time moving them to the surface o
> ---

### Code 20

> import requests
> for u in ["https://paulbourke.net/geometry/circlesphere/source1.c","https://paulbourke.net/geometry/spherepoints/source1.c"]:
>     r=requests.get(u,timeout=20);print(u,r.status_code,len(r.text))
>     if r.status_code==200 and "sphere" in r.text.lower() or "main" in r.text: print(r.text[:6000]);break

### Output 20

> https://paulbourke.net/geometry/circlesphere/source1.c 200 2763
> #include "stdio.h"
> #include "stdlib.h"
> #include "math.h"
> 
> /*
>    Create N points on a sphere aproximately equi-distant from each other
>    Basically, N points are randomly placed on the sphere and then moved
>    around until then moved around until the minimal distance between the
>    closed two points is minimaised.
>    Paul Bourke, July 1996
> */
> 
> #define ABS(x) (x < 0 ? -(x) : (x))
> 
> typedef struct {
>   double x,y,z;
> } XYZ;
> 
> void Normalise(XYZ *,double);
> double Distance(XYZ,XYZ);
> 
> /*
>    Called with three arguments, the number of points to distribute, the
>    radius of the sphere, and the maximum number of iterations to perform.
> */
> int main(argc,argv)
> int argc;
> char **argv;
> {
>    int i,j,n;
>    int counter = 0,countmax = 100;
>    int minp1,minp2;
>    double r,d,mind,maxd;
>    XYZ p[1000],p1,p2;
> 
>    /* Check we have the right number of arguments */
>    if (argc < 4) {
>       fprintf(stderr,"Usage: %s npoints radius niterations\n",argv[0]);
>       exit(0);
>    }
>    if ((n = atoi(argv[1])) < 2)
>       n = 3;
>    if ((r = atof(argv[2])) < 0.001)
>       r = 0.001;
>    if ((countmax = atoi(argv[3])) < 100)
>       countmax = 100;
> 
>    /* Create the initial random cloud */
>    for (i=0;i<n;i++) {
>        p[i].x = (rand()%1000)-500;
>        p[i].y = (rand()%1000)-500;
>        p[i].z = (rand()%1000)-500;
>        Normalise(&p[i],r);
>     }
> 
>     while (counter < countmax) {
> 
>         /* Find the closest two points */
>         minp1 = 0;
>         minp2 = 1;
>         mind = Distance(p[minp1],p[minp2]);
>         maxd = mind;
>         for (i=0;i<n-1;i++) {
>             for (j=i+1;j<n;j++) {
>                 if ((d = Distance(p[i],p[j])) < mind) {
>                    mind = d;
>                    minp1 = i;
>                    minp2 = j;
>                 }
>                 if (d > maxd)
>                    maxd = d;
>             }
>         }
> 
>         /*
>            Move the two minimal points apart, in this case by 1%
>            but should really vary this for refinement
>         */
>         p1 = p[minp1];
>         p2 = p[minp2];
>         p[minp2].x = p1.x + 1.01 * (p2.x - p1.x);
>         p[minp2].y = p1.y + 1.01 * (p2.y - p1.y);
>         p[minp2].z = p1.z + 1.01 * (p2.z - p1.z);
>         p[minp1].x = p1.x - 0.01 * (p2.x - p1.x);
>         p[minp1].y = p1.y - 0.01 * (p2.y - p1.y);
>         p[minp1].z = p1.z - 0.01 * (p2.z - p1.z);
>         Normalise(&p[minp1],r);
>         Normalise(&p[minp2],r);
> 
>         counter++;
>     }
> 
>     /* Write out the points in your favorite format */
> 
> }
> 
> void Normalise(p,r)
> XYZ *p;
> double r;
> {
>    double l;
> 
>    l = r / sqrt(p->x*p->x + p->y*p->y + p->z*p->z);
>    p->x *= l;
>    p->y *= l;
>    p->z *= l;
> }
> 
> double Distance(p1,p2)
> XYZ p1,p2;
> {
>    XYZ p;
> 
>    p.x = p1.x - p2.x;
>    p.y = p1.y - p2.y;
>    p.z = p1.z - p2.z;
>    return(sqrt(p.x*p.x + p.y*p.y + p.z*p.z));
> }

### Code 21

> import numpy as np
> from scipy.spatial.distance import pdist, squareform
> def norm(p,r): return p*r/np.linalg.norm(p,axis=-1,keepdims=True)
> def bourke(n,r,iters,seed=0):
>     rng=np.random.default_rng(seed); p=norm(rng.integers(-500,500,(n,3)).astype(float)+1e-9,r)
>     for _ in range(iters):
>         D=squareform(pdist(p)); np.fill_diagonal(D,np.inf)
>         i,j=np.unravel_index(np.argmin(D),D.shape)
>         p1,p2=p[i].copy(),p[j].copy()
>         p[j]=p1+1.01*(p2-p1); p[i]=p1-0.01*(p2-p1)
>         p[i]=norm(p[i],r); p[j]=norm(p[j],r)
>     return p
> def repel(n,r,iters=3000,seed=0):
>     rng=np.random.default_rng(seed); p=norm(rng.normal(size=(n,3)),r)
>     for k in range(iters):
>         d=p[:,None]-p[None]; dist=np.linalg.norm(d,axis=-1)+np.eye(n)
>         f=(d/dist[...,None]**3).sum(1); f-= (f*p).sum(1,keepdims=True)*p/r**2
>         p=norm(p+0.05*f/np.abs(f).max()*r*0.02,r)
>     return p
> def nn(p): D=squareform(pdist(p));np.fill_diagonal(D,np.inf);return D.min(1)
> r=10; n=int(round(4*np.pi*r**2/(np.sqrt(3)/2*9)))
> print("N =",n)
> for name,p in [("Bourke 100 it",bourke(n,r,100)),("Bourke 1000 it",bourke(n,r,1000)),("Bourke 10000 it",bourke(n,r,10000)),("repulsion",repel(n,r))]:
>     d=nn(p);print(f"{name:16s} nearest-neighbour: mean {d.mean():.2f}  min {d.min():.2f}  max {d.max():.2f}  sd {d.std():.2f} Å")

### Output 21

> N = 161
> Bourke 100 it    nearest-neighbour: mean 1.34  min 0.23  max 3.29  sd 0.67 Å
> Bourke 1000 it   nearest-neighbour: mean 1.44  min 0.98  max 3.29  sd 0.52 Å
> Bourke 10000 it  nearest-neighbour: mean 2.19  min 2.15  max 3.26  sd 0.13 Å
> repulsion        nearest-neighbour: mean 2.83  min 2.69  max 2.98  sd 0.07 Å

### Code 22

> code = '''
> import numpy as np
> from scipy.spatial.distance import pdist, squareform
> 
> def _norm(p, r):
>     return p * r / np.linalg.norm(p, axis=-1, keepdims=True)
> 
> def points_bourke(n, r, rounds=10000, seed=0):
>     """Bourke's method: random points, repeatedly push the closest pair 1% apart."""
>     rng = np.random.default_rng(seed)
>     p = _norm(rng.integers(-500, 500, (n, 3)).astype(float) + 1e-9, r)
>     for _ in range(rounds):
>         D = squareform(pdist(p)); np.fill_diagonal(D, np.inf)
>         i, j = np.unravel_index(np.argmin(D), D.shape)
>         p1, p2 = p[i].copy(), p[j].copy()
>         p[j] = p1 + 1.01 * (p2 - p1)
>         p[i] = p1 - 0.01 * (p2 - p1)
>         p[[i, j]] = _norm(p[[i, j]], r)
>     return p
> 
> def points_repulsion(n, r, steps=3000, seed=0):
>     """Equal charges repelling each other on the sphere surface."""
>     rng = np.random.default_rng(seed)
>     p = _norm(rng.normal(size=(n, 3)), r)
>     for _ in range(steps):
>         d = p[:, None] - p[None]
>         dist = np.linalg.norm(d, axis=-1) + np.eye(n)
>         f = (d / dist[..., None] ** 3).sum(1)
>         f -= (f * p).sum(1, keepdims=True) * p / r**2      # keep only the sideways part
>         p = _norm(p + 0.001 * r * f / np.abs(f).max(), r)
>     return p
> 
> def build_cap(r=10.0, method="repulsion", spacing=3.0, offset=0.0,
>               cap_radius=7.0, seed=0, **kw):
>     """Return methane positions, central-atom position, probe position (all in angstrom).
>     offset > 0 moves the central atom outward (more exposed), < 0 inward, along the axis."""
>     n = int(round(4 * np.pi * r**2 / (np.sqrt(3) / 2 * spacing**2)))
>     gen = points_repulsion if method == "repulsion" else points_bourke
>     pts = gen(n, r, seed=seed, **kw)
>     top = pts[np.argmax(pts[:, 2])]                         # the point that holds the central N
>     axis = top / np.linalg.norm(top)                        # centre -> N direction
>     keep = pts[np.linalg.norm(pts - top, axis=1) < cap_radius]
>     keep = keep[np.linalg.norm(keep - top, axis=1) > 1e-6]  # the N point itself is not a methane
>     central = top + offset * axis
>     probe = central + 7.0 * axis
>     return keep, central, probe, axis
> 
> def spacing_report(pts):
>     D = squareform(pdist(pts)); np.fill_diagonal(D, np.inf); d = D.min(1)
>     return f"{len(pts)} methanes, nearest-neighbour mean {d.mean():.2f} min {d.min():.2f} max {d.max():.2f} A"
> '''
> open("cap_builder.py","w").write(code)
> import importlib, cap_builder; importlib.reload(cap_builder)
> from cap_builder import *
> for m,kw in [("repulsion",{}),("bourke",{"rounds":3000})]:
>     k,c,p,a=build_cap(10,m,**kw); print(m, spacing_report(k), "| probe-central dist", round(float(np.linalg.norm(p-c)),2))

### Output 22

> Traceback (most recent call last):
>   File "<kernel:6>", line 53, in <module>
>     import importlib, cap_builder; importlib.reload(cap_builder)
>     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
> ModuleNotFoundError: No module named 'cap_builder'

### Code 23

> import os,sys; sys.path.append(os.getcwd())
> import cap_builder; from cap_builder import *
> import numpy as np
> for m,kw in [("repulsion",{}),("bourke",{"rounds":3000})]:
>     k,c,p,a=build_cap(10,m,**kw); print(m, spacing_report(k), "| probe-central dist", round(float(np.linalg.norm(p-c)),2))

### Output 23

> repulsion 18 methanes, nearest-neighbour mean 2.83 min 2.76 max 2.90 A | probe-central dist 7.0
> bourke 23 methanes, nearest-neighbour mean 1.74 min 1.52 max 2.82 A | probe-central dist 7.0

### Code 24

> c = host.compute.create('phoenix')
> r = c.call_command("ls -la /alexandria1/xexterns/gioakeimidis/hackathon 2>&1 | head -30; echo ---; hostname; df -h /alexandria1 2>&1 | tail -2",
>                    intent="List the hackathon folder (read-only) to see if it is visible from phoenix")
> print(r.exit_code); print(r.stdout[-2500:]); print(r.stderr[-500:])

### Output 24

> 255
> 
> Connection closed by UNKNOWN port 65535

### Code 25

> mkdir -p t && cd t && cp "$(python - <<'EOF'
> print(__import__('os').path.abspath('../cap_builder.py'))
> EOF
> )" . 2>/dev/null; ls
> cat > run_cap.py <<'EOF'
> from cap_builder import build_cap, spacing_report
> 
> methanes, central, probe, axis = build_cap(r=10, method="repulsion")
> print(spacing_report(methanes))
> 
> methanes_b, central_b, probe_b, _ = build_cap(r=10, method="bourke", rounds=3000, seed=1)
> print(spacing_report(methanes_b))
> EOF
> time python run_cap.py

### Output 25

> cap_builder.py
> 
> Traceback (most recent call last):
>   File "./t/run_cap.py", line 1, in <module>
>     from cap_builder import build_cap, spacing_report
> ModuleNotFoundError: No module named 'cap_builder'
> real	0m0.013s
> user	0m0.006s
> sys	0m0.005s

### Code 26

> cd t && time PYTHONPATH=. python run_cap.py

### Output 26

> 18 methanes, nearest-neighbour mean 2.83 min 2.76 max 2.90 A
> 17 methanes, nearest-neighbour mean 1.87 min 1.52 max 3.12 A
> 
> real	0m3.575s
> user	0m3.028s
> sys	0m0.203s

### Code 27

> wc -l t/cap_builder.py; wc -l t/run_cap.py

### Output 27

> 50 t/cap_builder.py
>        7 t/run_cap.py

### Code 28

> import os,sys; sys.path.append(os.getcwd()); sys.path.append(os.path.join(os.getcwd(),"t"))
> import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
> from cap_builder import build_cap, spacing_report
> caps={"Repulsion (regular)":build_cap(10,"repulsion"),"Bourke, 3000 rounds (paper-style)":build_cap(10,"bourke",rounds=3000,seed=1)}
> fig=plt.figure(figsize=(11,5.2))
> for k,(title,(m,c,p,ax_)) in enumerate(caps.items()):
>     a=fig.add_subplot(1,2,k+1,projection="3d")
>     a.scatter(*m.T,s=140,c="#7a7a7a",edgecolor="k",label="methane position")
>     a.scatter(*c,s=260,c="#d62728",edgecolor="k",label="central atom (acetonitrile N)")
>     a.scatter(*p,s=200,c="#1f77b4",edgecolor="k",label="probe start, 7 Å out")
>     a.plot(*zip(c,p),c="#1f77b4",lw=1.5)
>     ctr=np.vstack([m,c,p]).mean(0); h=9
>     a.set_xlim(ctr[0]-h,ctr[0]+h);a.set_ylim(ctr[1]-h,ctr[1]+h);a.set_zlim(ctr[2]-h,ctr[2]+h)
>     a.set_xlabel("x (Å)");a.set_ylabel("y (Å)");a.set_zlabel("z (Å)")
>     a.set_title(f"{title}\n"+spacing_report(m).replace("nearest-neighbour","NN"),fontsize=9)
>     a.view_init(elev=20,azim=40)
>     if k==0:a.legend(loc="upper left",fontsize=7,frameon=False)
>     with open(f"cap_{'repulsion' if k==0 else 'bourke'}.xyz","w") as f:
>         f.write(f"{len(m)+2}\n{title}\n")
>         for x in m:f.write("C %.3f %.3f %.3f\n"%tuple(x))
>         f.write("N %.3f %.3f %.3f\n"%tuple(c)); f.write("O %.3f %.3f %.3f\n"%tuple(p))
> fig.tight_layout();fig.savefig("caps_step1.png",dpi=200)
> print(open("cap_repulsion.xyz").read()[:120])

### Output 28

> 20
> Repulsion (regular)
> C 1.947 0.889 9.768
> C -3.681 -0.995 9.244
> C -2.443 4.650 8.509
> C -1.223 -2.756 9.535
> C 4.545 1.72
> 
> Matplotlib is building the font cache; this may take a moment.

### Code 29

> import fitz,re
> doc=fitz.open(host.artifact_path("aaed6795-89b2-4c0d-950a-2b76507cb1ba"))
> for i,pg in enumerate(doc):
>     t=pg.get_text()
>     for m in re.finditer(r"HEADER\s+(\S+)",t): print("page",i+1,"header:",m.group(1))
> txt="\n".join(pg.get_text() for pg in doc)
> blocks=re.split(r"(?=HEADER\s+system_)",txt)[1:]
> for b in blocks:
>     name=re.match(r"HEADER\s+(\S+)",b).group(1)
>     end=b.find("END"); b=b[:end] if end>0 else b
>     meth=re.findall(r"ATOM\s+\d+\s+C1\s+CH4\s+A\s+(\d+)",b)
>     print(name,"methanes:",len(meth),"unique residues:",len(set(meth)))

### Output 29

> Traceback (most recent call last):
>   File "<kernel:11>", line 1, in <module>
>     import fitz,re
> ModuleNotFoundError: No module named 'fitz'

### Code 30

> import pypdfium2 as pdfium, re
> pdf=pdfium.PdfDocument(host.artifact_path("aaed6795-89b2-4c0d-950a-2b76507cb1ba"))
> pages=[pdf[i].get_textpage().get_text_range() for i in range(len(pdf))]
> for i,t in enumerate(pages):
>     for m in re.finditer(r"HEADER\s+(\S+)",t): print("page",i+1,"header:",m.group(1))
> txt="\n".join(pages)
> for b in re.split(r"(?=HEADER\s+system_)",txt)[1:]:
>     name=re.match(r"HEADER\s+(\S+)",b).group(1)
>     e=b.find("END"); b=b[:e] if e>0 else b
>     meth=re.findall(r"ATOM\s+\d+\s+C1\s+CH4\s+A\s+(\d+)",b)
>     print(name,"methanes:",len(meth),"unique:",len(set(meth)))

### Output 30

> page 14 header: system_R5_100
> page 15 header: system_R7_100
> page 15 header: system_R10_100
> system_R5_100 methanes: 15 unique: 15
> system_R7_100 methanes: 17 unique: 17
> system_R10_100 methanes: 18 unique: 18

### Code 31

> import pypdfium2 as pdfium, re, sys, os, shutil, numpy as np
> pdf=pdfium.PdfDocument(host.artifact_path("aaed6795-89b2-4c0d-950a-2b76507cb1ba"))
> txt="\n".join(pdf[i].get_textpage().get_text_range() for i in range(len(pdf)))
> # independent count: any CH4 residue-name token inside each HEADER..END block
> for b in re.split(r"(?=HEADER\s+system_)",txt)[1:]:
>     name=re.match(r"HEADER\s+(\S+)",b).group(1); e=b.find("END"); b=b[:e]
>     atoms=re.findall(r"ATOM\s+(\d+)\s+(\S+)\s+(\S+)\s+A\s+(\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)",b)
>     ch4=[a for a in atoms if a[2]=="CH4"]; other={a[2] for a in atoms if a[2]!="CH4"}
>     print(name,"CH4:",len(ch4),"other residues:",other)
>     P=np.array([[float(x) for x in a[4:7]] for a in ch4])
>     # nearest-neighbour spacing of the paper's methanes
>     D=np.linalg.norm(P[:,None]-P[None],axis=-1);np.fill_diagonal(D,1e9);d=D.min(1)
>     print("   paper cap NN spacing: mean %.2f min %.2f max %.2f A"%(d.mean(),d.min(),d.max()))
> # builder at the three radii
> vid=host.artifacts(filename='cap_builder.py',exact=True)['artifacts'][0]['latest_version_id']
> shutil.copy(host.artifact_path(vid),"cap_builder.py"); sys.path.append(os.getcwd())
> from cap_builder import build_cap
> for r in (5,7,10):
>     print("builder r=%d (repulsion):"%r,[len(build_cap(r,"repulsion",seed=s)[0]) for s in range(3)])

### Output 31

> system_R5_100 CH4: 15 other residues: set()
>    paper cap NN spacing: mean 2.99 min 2.97 max 3.03 A
> system_R7_100 CH4: 17 other residues: set()
>    paper cap NN spacing: mean 2.99 min 2.98 max 3.01 A
> system_R10_100 CH4: 18 other residues: set()
>    paper cap NN spacing: mean 3.02 min 3.00 max 3.05 A
> builder r=5 (repulsion): [18, 16, 18]
> builder r=7 (repulsion): [18, 17, 17]
> builder r=10 (repulsion): [18, 18, 18]

### Code 32

> import pypdfium2 as pdfium, re, sys, os, shutil, numpy as np
> from scipy.spatial.distance import pdist, squareform
> sys.path.append(os.getcwd())
> import cap_builder as cb
> # --- paper caps: methanes + central N (CCN N1) ---
> pdf=pdfium.PdfDocument(host.artifact_path("aaed6795-89b2-4c0d-950a-2b76507cb1ba"))
> txt="\n".join(pdf[i].get_textpage().get_text_range() for i in range(len(pdf)))
> paper={}
> for b in re.split(r"(?=HEADER\s+system_)",txt)[1:]:
>     name=re.match(r"HEADER\s+system_(\S+)",b).group(1); b=b[:b.find("END")]
>     A=re.findall(r"ATOM\s+\d+\s+(\S+)\s+(\S+)\s+A\s+(\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)",b)
>     meth=np.array([[float(x) for x in a[3:]] for a in A if a[1]=="CH4"])
>     nit=[np.array([float(x) for x in a[3:]]) for a in A if a[1]=="CCN" and a[0]=="N1"][0]
>     nh3=[np.array([float(x) for x in a[3:]]) for a in A if a[1]=="NH3"][0]
>     paper[name]=(meth,nit,nh3)
> for k,(m,n,p) in paper.items():
>     print(k,"N->NH3 dist %.2f"%np.linalg.norm(p-n),"| methane dist to N sorted:",np.round(np.sort(np.linalg.norm(m-n,axis=1)),1)[[0,-1]],
>           "| mean dist methane->sphere-centre unknown")
> # --- tune N so full-sphere NN spacing = 3.0 ---
> def full_nn(r,n,seed=0):
>     P=cb.points_repulsion(n,r,seed=seed); D=squareform(pdist(P)); np.fill_diagonal(D,np.inf); return D.min(1).mean()
> best={}
> for r in (5,7,10):
>     cands=range(int(4*np.pi*r**2/9/1.1), int(4*np.pi*r**2/9/0.7))
>     scores={n:abs(full_nn(r,n)-3.0) for n in cands}
>     n=min(scores,key=scores.get); best[r]=n; print("r=%d tuned N=%d NN=%.3f"%(r,n,full_nn(r,n)))

### Output 32

> Traceback (most recent call last):
>   File "<kernel:3>", line 13, in <module>
>     nit=[np.array([float(x) for x in a[3:]]) for a in A if a[1]=="CCN" and a[0]=="N1"][0]
>         ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^
> IndexError: list index out of range

### Code 33

> paper={}
> for b in re.split(r"(?=HEADER\s+system_)",txt)[1:]:
>     name=re.match(r"HEADER\s+system_(\S+)",b).group(1); b=b[:b.find("END")]
>     A=re.findall(r"ATOM\s+\d+\s+(\S+)\s+(\S+)\s+(?:A\s+)?(\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)",b)
>     meth=np.array([[float(x) for x in a[3:]] for a in A if a[1]=="CH4"])
>     nit=[np.array([float(x) for x in a[3:]]) for a in A if a[1]=="CCN" and a[0]=="N1"][0]
>     nh3=[np.array([float(x) for x in a[3:]]) for a in A if a[1]=="NH3"][0]
>     paper[name]=(meth,nit,nh3)
>     print(name,"methanes",len(meth),"| N...NH3 start dist %.2f A"%np.linalg.norm(nh3-nit),
>           "| methane->N dist range %.1f-%.1f A"%tuple(np.sort(np.linalg.norm(meth-nit,axis=1))[[0,-1]]))
> def full_nn(r,n,seed=0):
>     P=cb.points_repulsion(n,r,seed=seed); D=squareform(pdist(P)); np.fill_diagonal(D,np.inf); return D.min(1).mean()
> best={}
> for r in (5,7,10):
>     lo,hi=int(4*np.pi*r**2/9/1.2),int(4*np.pi*r**2/9/0.8)
>     scores={n:abs(full_nn(r,n)-3.0) for n in range(lo,hi)}
>     n=min(scores,key=scores.get); best[r]=n; print("r=%d tuned N=%d full-sphere NN=%.3f"%(r,n,full_nn(r,n)))

### Output 33

> R5_100 methanes 15 | N...NH3 start dist 7.00 A | methane->N dist range 3.0-6.2 A
> R7_100 methanes 17 | N...NH3 start dist 7.00 A | methane->N dist range 3.0-6.7 A
> R10_100 methanes 18 | N...NH3 start dist 7.01 A | methane->N dist range 3.0-6.7 A
> r=5 tuned N=34 full-sphere NN=2.982
> r=7 tuned N=70 full-sphere NN=2.996
> r=10 tuned N=144 full-sphere NN=3.004

### Code 34

> s=open("cap_builder.py").read()
> s=s.replace('def build_cap(r=10.0, method="repulsion", spacing=3.0, offset=0.0,\n              cap_radius=7.0, seed=0, **kw):',
>  'TUNED_N = {5: 34, 7: 70, 10: 144}   # full-sphere point counts that give ~3.0 A neighbour spacing\n\ndef build_cap(r=10.0, method="repulsion", spacing=3.0, offset=0.0,\n              cap_radius=7.0, seed=0, n_points=None, **kw):')
> s=s.replace('    n = int(round(4 * np.pi * r**2 / (np.sqrt(3) / 2 * spacing**2)))',
>  '    if n_points is not None:\n        n = n_points\n    elif r in TUNED_N and abs(spacing - 3.0) < 1e-9:\n        n = TUNED_N[r]\n    else:                                   # rough estimate; check spacing_report\n        n = int(round(4 * np.pi * r**2 / (0.974 * spacing**2)))')
> open("cap_builder.py","w").write(s)
> import importlib; importlib.reload(cb)
> def prof(P,c): return np.sort(np.linalg.norm(P-c,axis=1))
> for r,key in [(5,"R5_100"),(7,"R7_100"),(10,"R10_100")]:
>     m,n,p=paper[key]; pd_=prof(m,n)
>     counts=[];nn_means=[];rms=[]
>     for seed in range(5):
>         k,c,pr,ax=cb.build_cap(r,"repulsion",seed=seed); counts.append(len(k))
>         D=squareform(pdist(k));np.fill_diagonal(D,np.inf);nn_means.append(D.min(1).mean())
>         if len(k)==len(m): rms.append(np.sqrt(np.mean((prof(k,c)-pd_)**2)))
>     print(f"r={r}: paper {len(m)} methanes | builder counts over 5 seeds {counts} | NN mean {np.mean(nn_means):.2f} (paper {np.round(np.sort(squareform(pdist(m))+np.eye(len(m))*1e9,axis=1)[:,0].mean(),2)})"
>           f" | RMS gap in distance-to-N profile when counts match: {np.round(rms,2) if rms else 'n/a'}")

### Output 34

> r=5: paper 15 methanes | builder counts over 5 seeds [16, 14, 15, 15, 15] | NN mean 3.01 (paper 2.99) | RMS gap in distance-to-N profile when counts match: [0.23 0.38 0.38]
> r=7: paper 17 methanes | builder counts over 5 seeds [17, 17, 16, 17, 17] | NN mean 3.01 (paper 2.99) | RMS gap in distance-to-N profile when counts match: [0.23 0.2  0.16 0.15]
> r=10: paper 18 methanes | builder counts over 5 seeds [18, 17, 15, 18, 18] | NN mean 3.01 (paper 3.02) | RMS gap in distance-to-N profile when counts match: [0.16 0.18 0.18]

### Code 35

> import numpy as np, re, sys, os, importlib
> from scipy.optimize import linear_sum_assignment
> from scipy.spatial.distance import cdist
> sys.path.append(os.getcwd()); import cap_builder as cb; importlib.reload(cb)
> 
> def rot_to_z(v):
>     v=v/np.linalg.norm(v); z=np.array([0,0,1.]); c=v@z
>     if c>0.999999: return np.eye(3)
>     if c<-0.999999: return np.diag([1,-1,-1.])
>     k=np.cross(v,z); s=np.linalg.norm(k); K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]])
>     return np.eye(3)+K+K@K*((1-c)/s**2)
> def frame_paper(m,n,p): R=rot_to_z(p-n); return (m-n)@R.T
> def frame_builder(k,c,pr): R=rot_to_z(pr-c); return (k-c)@R.T
> def rz(t): return np.array([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1]])
> def best_match(A,B):
>     """A,B (n,3) with n equal; scan azimuth + mirror, Hungarian match; return min RMSD and per-atom errors"""
>     best=(9e9,None)
>     for mir in (1,-1):
>         Bm=B*np.array([mir,1,1])
>         for t in np.linspace(0,2*np.pi,721,endpoint=False):
>             X=Bm@rz(t).T; D=cdist(A,X); i,j=linear_sum_assignment(D); e=D[i,j]
>             r=np.sqrt(np.mean(e**2))
>             if r<best[0]: best=(r,e)
>     return best
> rows=[]
> for r,key in [(5,"R5_100"),(7,"R7_100"),(10,"R10_100")]:
>     m,n,p=paper[key]; A=frame_paper(m,n,p)
>     print(key,"paper methane z (rel. to N) mean %.2f -> cap sits behind N:"%A[:,2].mean(), A[:,2].mean()<0)
>     for seed in range(8):
>         k,c,pr,ax=cb.build_cap(r,"repulsion",seed=seed)
>         if len(k)!=len(m): continue
>         B=frame_builder(k,c,pr); rms,e=best_match(A,B)
>         rows.append((key,seed,rms,e.max())); print(f"  seed {seed}: n={len(k)}  RMSD {rms:.2f} A  worst atom {e.max():.2f} A")
> # null: how big is the RMSD between two *different* paper-like caps? compare R10 builder seeds with each other
> k0=cb.build_cap(10,"repulsion",seed=0); k1=cb.build_cap(10,"repulsion",seed=3)
> if len(k0[0])==len(k1[0]):
>     print("builder vs builder (R10, seed0 vs seed3) RMSD %.2f"%best_match(frame_builder(*k0[:3]),frame_builder(*k1[:3]))[0])

### Output 35

> R5_100 paper methane z (rel. to N) mean 2.27 -> cap sits behind N: False
>   seed 2: n=15  RMSD 5.24 A  worst atom 7.29 A
>   seed 3: n=15  RMSD 5.27 A  worst atom 7.45 A
>   seed 4: n=15  RMSD 5.27 A  worst atom 7.45 A
>   seed 5: n=15  RMSD 5.27 A  worst atom 7.45 A
>   seed 6: n=15  RMSD 5.27 A  worst atom 7.56 A
> R7_100 paper methane z (rel. to N) mean 1.79 -> cap sits behind N: False
>   seed 0: n=17  RMSD 4.07 A  worst atom 6.10 A
>   seed 1: n=17  RMSD 4.07 A  worst atom 6.10 A
>   seed 3: n=17  RMSD 4.10 A  worst atom 6.34 A
>   seed 4: n=17  RMSD 4.07 A  worst atom 6.20 A
>   seed 5: n=17  RMSD 4.09 A  worst atom 5.93 A
>   seed 6: n=17  RMSD 4.09 A  worst atom 5.93 A
>   seed 7: n=17  RMSD 4.07 A  worst atom 5.91 A
> R10_100 paper methane z (rel. to N) mean 1.29 -> cap sits behind N: False
>   seed 0: n=18  RMSD 2.95 A  worst atom 4.53 A
>   seed 3: n=18  RMSD 2.94 A  worst atom 4.29 A
>   seed 4: n=18  RMSD 2.95 A  worst atom 4.37 A
>   seed 5: n=18  RMSD 2.95 A  worst atom 4.56 A
> builder vs builder (R10, seed0 vs seed3) RMSD 0.27

### Code 36

> s=open("cap_builder.py").read()
> s=s.replace("axis = top / np.linalg.norm(top)                        # centre -> N direction",
>             "axis = -top / np.linalg.norm(top)                       # N -> sphere centre (cup opens this way)")
> s=s.replace("central = top + offset * axis","central = top + offset * axis                            # offset > 0: N moves toward the centre (more exposed)")
> s=s.replace("offset > 0 moves the central atom outward (more exposed), < 0 inward, along the axis.",
>             "offset > 0 moves the central atom toward the sphere centre (protrudes into the cup, more exposed); < 0 moves it away (more buried). The probe sits 7 A from the central atom, inside the cup.")
> open("cap_builder.py","w").write(s); importlib.reload(cb)
> rows=[]
> for r,key in [(5,"R5_100"),(7,"R7_100"),(10,"R10_100")]:
>     m,n,p=paper[key]; A=frame_paper(m,n,p)
>     ok=[]
>     for seed in range(8):
>         k,c,pr,ax=cb.build_cap(r,"repulsion",seed=seed)
>         if len(k)!=len(m): continue
>         B=frame_builder(k,c,pr); rms,e=best_match(A,B); ok.append((seed,round(rms,2),round(e.max(),2)))
>     print(key,"builder methane z mean %.2f vs paper %.2f"%(frame_builder(*cb.build_cap(r,'repulsion',seed=ok[0][0])[:3])[:,2].mean(),A[:,2].mean()))
>     print("   (seed, RMSD A, worst atom A):",ok)

### Output 36

> R5_100 builder methane z mean 2.46 vs paper 2.27
>    (seed, RMSD A, worst atom A): [(2, np.float64(0.52), np.float64(0.79)), (3, np.float64(0.99), np.float64(1.69)), (4, np.float64(0.99), np.float64(1.71)), (5, np.float64(0.99), np.float64(1.68)), (6, np.float64(1.03), np.float64(1.71))]
> R7_100 builder methane z mean 1.85 vs paper 1.79
>    (seed, RMSD A, worst atom A): [(0, np.float64(0.6), np.float64(1.08)), (1, np.float64(0.52), np.float64(1.07)), (3, np.float64(0.48), np.float64(1.0)), (4, np.float64(0.44), np.float64(0.73)), (5, np.float64(0.6), np.float64(1.05)), (6, np.float64(0.6), np.float64(1.04)), (7, np.float64(0.34), np.float64(0.71))]
> R10_100 builder methane z mean 1.35 vs paper 1.29
>    (seed, RMSD A, worst atom A): [(0, np.float64(0.33), np.float64(0.69)), (3, np.float64(0.31), np.float64(0.56)), (4, np.float64(0.3), np.float64(0.56)), (5, np.float64(0.33), np.float64(0.62))]

### Code 37

> import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
> def aligned(A,B):
>     best=(9e9,None)
>     for mir in (1,-1):
>         Bm=B*np.array([mir,1,1])
>         for t in np.linspace(0,2*np.pi,721,endpoint=False):
>             X=Bm@rz(t).T; D=cdist(A,X); i,j=linear_sum_assignment(D); r=np.sqrt(np.mean(D[i,j]**2))
>             if r<best[0]: best=(r,X[j.argsort()] if False else X)
>     return best
> fig=plt.figure(figsize=(13,4.6))
> for q,(r,key,seed) in enumerate([(5,"R5_100",2),(7,"R7_100",7),(10,"R10_100",4)]):
>     m,n,p=paper[key]; A=frame_paper(m,n,p); k,c,pr,_=cb.build_cap(r,"repulsion",seed=seed); B=frame_builder(k,c,pr)
>     rms,X=aligned(A,B); a=fig.add_subplot(1,3,q+1,projection="3d")
>     a.scatter(*A.T,s=120,c="#1f77b4",edgecolor="k",label="paper")
>     a.scatter(*X.T,s=60,c="#ff7f0e",edgecolor="k",label="rebuilt")
>     a.scatter(0,0,0,s=220,c="#d62728",edgecolor="k",label="central N"); a.scatter(0,0,7,s=160,c="#2ca02c",edgecolor="k",label="probe start")
>     a.set_title(f"{key}: RMSD {rms:.2f} Å (seed {seed})",fontsize=10); a.set_xlabel("x (Å)");a.set_ylabel("y (Å)");a.set_zlabel("z (Å)"); a.view_init(20,35)
>     if q==0:a.legend(fontsize=7,frameon=False,loc="upper left")
> fig.tight_layout(); fig.savefig("cap_overlay.png",dpi=200)

### Output 37

> Matplotlib is building the font cache; this may take a moment.

### Code 38

> import os,sys,importlib,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
> sys.path.append(os.getcwd()); import cap_builder as cb; importlib.reload(cb)
> caps={"Repulsion (regular)":("repulsion",cb.build_cap(10,"repulsion",seed=4)),
>       "Bourke, 3000 rounds (paper-style)":("bourke",cb.build_cap(10,"bourke",rounds=3000,seed=1))}
> fig=plt.figure(figsize=(11,5.2))
> for k,(title,(tag,(m,c,p,ax_))) in enumerate(caps.items()):
>     a=fig.add_subplot(1,2,k+1,projection="3d")
>     a.scatter(*m.T,s=140,c="#7a7a7a",edgecolor="k",label="methane position")
>     a.scatter(*c,s=260,c="#d62728",edgecolor="k",label="central atom (acetonitrile N)")
>     a.scatter(*p,s=200,c="#1f77b4",edgecolor="k",label="probe start, 7 Å away")
>     a.plot(*zip(c,p),c="#1f77b4",lw=1.5)
>     ctr=np.vstack([m,c,p]).mean(0); h=8
>     a.set_xlim(ctr[0]-h,ctr[0]+h);a.set_ylim(ctr[1]-h,ctr[1]+h);a.set_zlim(ctr[2]-h,ctr[2]+h)
>     a.set_xlabel("x (Å)");a.set_ylabel("y (Å)");a.set_zlabel("z (Å)")
>     a.set_title(f"{title}\n"+cb.spacing_report(m).replace("nearest-neighbour","NN"),fontsize=9); a.view_init(elev=20,azim=40)
>     if k==0:a.legend(loc="upper left",fontsize=7,frameon=False)
>     with open(f"cap_{tag}.xyz","w") as f:
>         f.write(f"{len(m)+2}\n{title}, cup opens towards probe\n")
>         for x in m:f.write("C %.3f %.3f %.3f\n"%tuple(x))
>         f.write("N %.3f %.3f %.3f\n"%tuple(c)); f.write("O %.3f %.3f %.3f\n"%tuple(p))
> fig.tight_layout(); fig.savefig("caps_step1.png",dpi=200)
> print([len(v[1][0]) for v in caps.values()], float(np.linalg.norm(caps["Repulsion (regular)"][1][2]-caps["Repulsion (regular)"][1][1])))

### Output 38

> [18, 14] 7.000000000000001

### Code 39

> a=host.artifacts(filename='cap_builder.py',exact=True)['artifacts'][0]
> print(a['latest_version_id']); print(open(host.artifact_path(a['latest_version_id'])).read())

### Output 39

> e97376d5-0d1d-49d8-b896-9faf4e28a6ea
> 
> import numpy as np
> from scipy.spatial.distance import pdist, squareform
> 
> def _norm(p, r):
>     return p * r / np.linalg.norm(p, axis=-1, keepdims=True)
> 
> def points_bourke(n, r, rounds=10000, seed=0):
>     """Bourke's method: random points, repeatedly push the closest pair 1% apart."""
>     rng = np.random.default_rng(seed)
>     p = _norm(rng.integers(-500, 500, (n, 3)).astype(float) + 1e-9, r)
>     for _ in range(rounds):
>         D = squareform(pdist(p)); np.fill_diagonal(D, np.inf)
>         i, j = np.unravel_index(np.argmin(D), D.shape)
>         p1, p2 = p[i].copy(), p[j].copy()
>         p[j] = p1 + 1.01 * (p2 - p1)
>         p[i] = p1 - 0.01 * (p2 - p1)
>         p[[i, j]] = _norm(p[[i, j]], r)
>     return p
> 
> def points_repulsion(n, r, steps=3000, seed=0):
>     """Equal charges repelling each other on the sphere surface."""
>     rng = np.random.default_rng(seed)
>     p = _norm(rng.normal(size=(n, 3)), r)
>     for _ in range(steps):
>         d = p[:, None] - p[None]
>         dist = np.linalg.norm(d, axis=-1) + np.eye(n)
>         f = (d / dist[..., None] ** 3).sum(1)
>         f -= (f * p).sum(1, keepdims=True) * p / r**2      # keep only the sideways part
>         p = _norm(p + 0.001 * r * f / np.abs(f).max(), r)
>     return p
> 
> TUNED_N = {5: 34, 7: 70, 10: 144}   # full-sphere point counts that give ~3.0 A neighbour spacing
> 
> def build_cap(r=10.0, method="repulsion", spacing=3.0, offset=0.0,
>               cap_radius=7.0, seed=0, n_points=None, **kw):
>     """Return methane positions, central-atom position, probe position (all in angstrom).
>     offset > 0 moves the central atom toward the sphere centre (protrudes into the cup, more exposed); < 0 moves it away (more buried). The probe sits 7 A from the central atom, inside the cup."""
>     if n_points is not None:
>         n = n_points
>     elif r in TUNED_N and abs(spacing - 3.0) < 1e-9:
>         n = TUNED_N[r]
>     else:                                   # rough estimate; check spacing_report
>         n = int(round(4 * np.pi * r**2 / (0.974 * spacing**2)))
>     gen = points_repulsion if method == "repulsion" else points_bourke
>     pts = gen(n, r, seed=seed, **kw)
>     top = pts[np.argmax(pts[:, 2])]                         # the point that holds the central N
>     axis = -top / np.linalg.norm(top)                       # N -> sphere centre (cup opens this way)
>     keep = pts[np.linalg.norm(pts - top, axis=1) < cap_radius]
>     keep = keep[np.linalg.norm(keep - top, axis=1) > 1e-6]  # the N point itself is not a methane
>     central = top + offset * axis                            # offset > 0: N moves toward the centre (more exposed)
>     probe = central + 7.0 * axis
>     return keep, central, probe, axis
> 
> def spacing_report(pts):
>     D = squareform(pdist(pts)); np.fill_diagonal(D, np.inf); d = D.min(1)
>     return f"{len(pts)} methanes, nearest-neighbour mean {d.mean():.2f} min {d.min():.2f} max {d.max():.2f} A"

### Code 40

> import os,sys,shutil
> a=host.artifacts(filename='cap_builder.py',exact=True)['artifacts'][0]
> shutil.copy(host.artifact_path(a['latest_version_id']),"cap_builder.py"); sys.path.append(os.getcwd())
> code='''import numpy as np
> from cap_builder import build_cap
> from scipy.spatial.distance import pdist, squareform
> 
> paper = {5: 15, 7: 17, 10: 18}       # methane counts printed in the SI (Boxes S1-S3)
> for r in (5, 7, 10):
>     counts = []
>     for seed in range(10):
>         m, c, p, axis = build_cap(r=r, seed=seed)
>         counts.append(len(m))
>         assert abs(np.linalg.norm(p - c) - 7.0) < 1e-6, "probe is not 7 A from the central atom"
>         # the cup must open towards the probe: methanes lie on the probe side of the central atom
>         assert np.mean((m - c) @ axis) > 0, "methanes are on the wrong side of the central atom"
>         D = squareform(pdist(m)); np.fill_diagonal(D, np.inf)
>         assert 2.5 < D.min(1).mean() < 3.5, "methane spacing is not near 3 A"
>     hit = sum(n == paper[r] for n in counts)
>     print(f"r={r}: paper {paper[r]} methanes; builder over 10 seeds {counts}; exact match in {hit}/10 seeds")
> print("all checks passed")
> '''
> open("check_cap.py","w").write(code)
> import subprocess; print(subprocess.run([sys.executable,"check_cap.py"],capture_output=True,text=True,env={**os.environ,"PYTHONPATH":os.getcwd()}))

### Output 40

> CompletedProcess(args=['./.venv/python/bin/python', 'check_cap.py'], returncode=0, stdout='r=5: paper 15 methanes; builder over 10 seeds [16, 14, 15, 15, 15, 15, 15, 16, 15, 16]; exact match in 6/10 seeds\nr=7: paper 17 methanes; builder over 10 seeds [17, 17, 16, 17, 17, 17, 17, 17, 17, 17]; exact match in 9/10 seeds\nr=10: paper 18 methanes; builder over 10 seeds [18, 17, 15, 18, 18, 18, 17, 17, 17, 18]; exact match in 5/10 seeds\nall checks passed\n', stderr='')

### Code 41

> cat > t_off.py <<'EOF'
> import numpy as np
> from cap_builder import build_cap
> for off in (-2.0, 0.0, 2.0):
>     m, c, p, ax = build_cap(r=10, seed=4, offset=off)
>     nearest = np.linalg.norm(m - c, axis=1).min()
>     print(f"offset {off:+.1f}: central-to-sphere-centre {np.linalg.norm(c):.2f} A (expect {10-off:.2f}), "
>           f"nearest methane {nearest:.2f} A, probe distance {np.linalg.norm(p-c):.2f} A, methanes {len(m)}")
> EOF
> cp ../cap_builder.py . 2>/dev/null; ls cap_builder.py && PYTHONPATH=. python t_off.py

### Output 41

> cap_builder.py
> offset -2.0: central-to-sphere-centre 12.00 A (expect 12.00), nearest methane 3.84 A, probe distance 7.00 A, methanes 18
> offset +0.0: central-to-sphere-centre 10.00 A (expect 10.00), nearest methane 2.99 A, probe distance 7.00 A, methanes 18
> offset +2.0: central-to-sphere-centre 8.00 A (expect 8.00), nearest methane 3.34 A, probe distance 7.00 A, methanes 18

### Code 42

> cd t 2>/dev/null || mkdir -p t && cd t
> cp ../cap_builder.py . 
> cat > run_cap.py <<'EOF'
> from cap_builder import build_cap, spacing_report
> 
> methanes, central, probe, axis = build_cap(r=10, method="repulsion")
> print(spacing_report(methanes))
> 
> methanes_b, central_b, probe_b, _ = build_cap(r=10, method="bourke", rounds=3000, seed=1)
> print(spacing_report(methanes_b))
> EOF
> time PYTHONPATH=. python run_cap.py

### Output 42

> 18 methanes, nearest-neighbour mean 3.01 min 2.95 max 3.15 A
> 14 methanes, nearest-neighbour mean 1.83 min 1.69 max 2.80 A
> 
> real	0m4.922s
> user	0m4.256s
> sys	0m0.303s

### Code 43

> import os,sys,shutil,subprocess
> a=host.artifacts(filename='cap_builder.py',exact=True)['artifacts'][0]
> shutil.copy(host.artifact_path(a['latest_version_id']),"cap_builder.py")
> code='''"""Step 2: put real molecules on a cap made by cap_builder.py and write a PDB file.
> 
>     python3 place_molecules.py --r 10 --seed 0 --offset 0 --out system_R10_100.pdb
> 
> Needs only numpy and cap_builder.py. Geometries are ideal textbook values, so run a
> minimisation before any simulation (the relaxation step does this).
> """
> import argparse
> import numpy as np
> from cap_builder import build_cap
> 
> def perpendicular_pair(a):
>     """Two unit vectors that are perpendicular to a and to each other."""
>     helper = np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 1.0, 0])
>     e1 = np.cross(a, helper); e1 /= np.linalg.norm(e1)
>     e2 = np.cross(a, e1)
>     return e1, e2
> 
> def methane(center, rng):
>     """C at `center`, four H in a tetrahedron (C-H 1.09 A), random orientation."""
>     t = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
>     q, _ = np.linalg.qr(rng.normal(size=(3, 3)))      # random rotation
>     if np.linalg.det(q) < 0: q[:, 0] *= -1
>     return [("C", center)] + [("H", center + 1.09 * (q @ v)) for v in t]
> 
> def acetonitrile(n_pos, a):
>     """N at n_pos, chain runs away from the probe. a = unit vector pointing to the probe."""
>     c1 = n_pos - 1.16 * a                              # nitrile carbon (C#N 1.16 A)
>     c2 = c1 - 1.46 * a                                 # methyl carbon (C-C 1.46 A)
>     e1, e2 = perpendicular_pair(a)
>     theta = np.radians(109.5)                          # H-C-C angle
>     atoms = [("N", n_pos), ("C", c1), ("C", c2)]
>     for phi in np.radians([0, 120, 240]):
>         d = np.cos(theta) * a + np.sin(theta) * (np.cos(phi) * e1 + np.sin(phi) * e2)
>         atoms.append(("H", c2 + 1.09 * d))
>     return atoms
> 
> def ammonia(n_pos, a):
>     """N at n_pos; one N-H points back at the nitrile N (a hydrogen bond start)."""
>     e1, e2 = perpendicular_pair(a)
>     atoms = [("N", n_pos), ("H", n_pos - 1.01 * a)]
>     cos_hh = np.cos(np.radians(106.7))
>     for phi in np.radians([120, 240]):
>         d = -cos_hh * a + np.sqrt(1 - cos_hh**2) * (np.cos(phi) * e1 + np.sin(phi) * e2)
>         atoms.append(("H", n_pos + 1.01 * d))
>     return atoms
> 
> def write_pdb(path, molecules):
>     """molecules = list of (resname, atoms). One residue per molecule."""
>     lines, serial = [], 1
>     for resid, (resname, atoms) in enumerate(molecules, start=1):
>         for k, (el, xyz) in enumerate(atoms, start=1):
>             name = f"{el}{k}"
>             lines.append("ATOM  %5d %-4s %3s A%4d    %8.3f%8.3f%8.3f  1.00  0.00          %2s" %
>                          (serial, name, resname, resid, *xyz, el))
>             serial += 1
>     lines.append("END")
>     open(path, "w").write("\\n".join(lines) + "\\n")
> 
> def min_contact(molecules):
>     """Smallest distance between atoms of different molecules (clash check)."""
>     best = 99.0
>     for i, (_, A) in enumerate(molecules):
>         for j, (_, B) in enumerate(molecules):
>             if j <= i: continue
>             a_xyz = np.array([x for _, x in A]); b_xyz = np.array([x for _, x in B])
>             d = np.linalg.norm(a_xyz[:, None] - b_xyz[None], axis=-1).min()
>             best = min(best, d)
>     return best
> 
> if __name__ == "__main__":
>     ap = argparse.ArgumentParser()
>     ap.add_argument("--r", type=float, default=10)
>     ap.add_argument("--seed", type=int, default=0)
>     ap.add_argument("--offset", type=float, default=0.0)
>     ap.add_argument("--out", default="system.pdb")
>     args = ap.parse_args()
>     methanes, central, probe, axis = build_cap(r=args.r, seed=args.seed, offset=args.offset)
>     rng = np.random.default_rng(args.seed)
>     mols = [("CH4", methane(p, rng)) for p in methanes]
>     mols.append(("CCN", acetonitrile(central, axis)))
>     mols.append(("NH3", ammonia(probe, axis)))
>     write_pdb(args.out, mols)
>     natoms = sum(len(a) for _, a in mols)
>     print(f"{len(methanes)} methanes, 1 acetonitrile, 1 ammonia, {natoms} atoms -> {args.out}")
>     print(f"closest contact between different molecules: {min_contact(mols):.2f} A")
>     print(f"N...N (acetonitrile N to ammonia N): {np.linalg.norm(probe - central):.2f} A")
> '''
> open("place_molecules.py","w").write(code)
> env={**os.environ,"PYTHONPATH":os.getcwd()}
> for args in (["--r","10","--seed","0","--offset","0","--out","system_R10_100.pdb"],
>              ["--r","10","--seed","0","--offset","2","--out","system_R10_080.pdb"],
>              ["--r","5","--seed","2","--offset","0","--out","system_R5_100.pdb"]):
>     r=subprocess.run([sys.executable,"place_molecules.py"]+args,capture_output=True,text=True,env=env); print(r.stdout,r.stderr[-400:])

### Output 43

> 18 methanes, 1 acetonitrile, 1 ammonia, 100 atoms -> system_R10_100.pdb
> closest contact between different molecules: 0.94 A
> N...N (acetonitrile N to ammonia N): 7.00 A
>  
> 18 methanes, 1 acetonitrile, 1 ammonia, 100 atoms -> system_R10_080.pdb
> closest contact between different molecules: 0.94 A
> N...N (acetonitrile N to ammonia N): 7.00 A
>  
> 15 methanes, 1 acetonitrile, 1 ammonia, 85 atoms -> system_R5_100.pdb
> closest contact between different molecules: 1.16 A
> N...N (acetonitrile N to ammonia N): 7.00 A

### Code 44

> import pypdfium2 as pdfium, re
> pdf=pdfium.PdfDocument(host.artifact_path("aaed6795-89b2-4c0d-950a-2b76507cb1ba"))
> t=pdf[13].get_textpage().get_text_range()
> b=t[t.find("HEADER"):]
> print("paper R5_100 residues/atoms listed per methane:", sorted(set(re.findall(r"ATOM\s+\d+\s+(\S+)\s+CH4",b))))
> print("paper CCN atom names:", re.findall(r"ATOM\s+\d+\s+(\S+)\s+CCN",b), "| NH3 atoms:", re.findall(r"ATOM\s+\d+\s+(\S+)\s+NH3",b))
> # which pair clashes in my output?
> import numpy as np
> L=[l for l in open("system_R10_100.pdb") if l.startswith("ATOM")]
> xyz=np.array([[float(l[30:38]),float(l[38:46]),float(l[46:54])] for l in L]); res=[int(l[22:26]) for l in L]; nm=[l[12:16].strip()+"/"+l[17:20] for l in L]
> D=np.linalg.norm(xyz[:,None]-xyz[None],axis=-1)
> bad=[(nm[i],res[i],nm[j],res[j],round(D[i,j],2)) for i in range(len(L)) for j in range(i+1,len(L)) if res[i]!=res[j] and D[i,j]<1.5]
> print(len(bad),"pairs <1.5 A, e.g.",bad[:4])

### Output 44

> paper R5_100 residues/atoms listed per methane: ['C1']
> paper CCN atom names: ['N1', 'C1', 'C2', 'H1', 'H2', 'H3'] | NH3 atoms: ['N1']
> 8 pairs <1.5 A, e.g. [('H5/CH4', 1, 'H2/CH4', 3, np.float64(1.29)), ('H5/CH4', 2, 'H4/CH4', 8, np.float64(1.39)), ('H4/CH4', 5, 'H2/CH4', 6, np.float64(1.4)), ('H2/CH4', 6, 'H5/CH4', 9, np.float64(1.25))]

### Code 45

> s=open("place_molecules.py").read()
> s=s.replace('''    python3 place_molecules.py --r 10 --seed 0 --offset 0 --out system_R10_100.pdb
> ''','''    python3 place_molecules.py --r 10 --seed 0 --offset 0 --out system_R10_100.pdb
> 
> Methane is a single united atom ("C1") by default, as in the paper's printed coordinates.
> Explicit-hydrogen methane (--methane explicit) clashes: neighbours are only ~3 A apart.
> ''')
> s=s.replace('''def acetonitrile(''','''def methane_united(center):
>     """One-site methane (a single Lennard-Jones sphere), as in the paper's SI coordinates."""
>     return [("C", center)]
> 
> def acetonitrile(''')
> s=s.replace('''    ap.add_argument("--out", default="system.pdb")''','''    ap.add_argument("--methane", choices=["united", "explicit"], default="united")
>     ap.add_argument("--out", default="system.pdb")''')
> s=s.replace('''    mols = [("CH4", methane(p, rng)) for p in methanes]''','''    make = methane_united if args.methane == "united" else (lambda p: methane(p, rng))
>     mols = [("CH4", make(p)) for p in methanes]''')
> open("place_molecules.py","w").write(s)
> env={**os.environ,"PYTHONPATH":os.getcwd()}
> for args in (["--r","10","--seed","0","--offset","0","--out","system_R10_100.pdb"],
>              ["--r","10","--seed","0","--offset","2","--out","system_R10_080.pdb"],
>              ["--r","5","--seed","2","--offset","0","--out","system_R5_100.pdb"],
>              ["--r","10","--seed","0","--methane","explicit","--out","explicit_test.pdb"]):
>     r=subprocess.run([sys.executable,"place_molecules.py"]+args,capture_output=True,text=True,env=env); print(" ".join(args[:6]));print(r.stdout,r.stderr[-300:])
> # compare nitrile geometry with paper R5_100: N-C, C-C, N->nearest methane
> import numpy as np
> L=[l for l in open("system_R5_100.pdb") if l.startswith("ATOM")]
> P=np.array([[float(l[30:38]),float(l[38:46]),float(l[46:54])] for l in L]); rn=[l[17:20] for l in L]
> N=P[[i for i,l in enumerate(L) if rn[i]=="CCN"][0]]; meth=P[[i for i,x in enumerate(rn) if x=="CH4"]]
> print("R5_100 rebuilt: nearest methane to N %.2f A (paper 3.0), farthest %.2f A (paper 6.2)"%tuple(np.sort(np.linalg.norm(meth-N,axis=1))[[0,-1]]))

### Output 45

> --r 10 --seed 0 --offset 0
> 18 methanes, 1 acetonitrile, 1 ammonia, 28 atoms -> system_R10_100.pdb
> closest contact between different molecules: 2.95 A
> N...N (acetonitrile N to ammonia N): 7.00 A
>  
> --r 10 --seed 0 --offset 2
> 18 methanes, 1 acetonitrile, 1 ammonia, 28 atoms -> system_R10_080.pdb
> closest contact between different molecules: 2.65 A
> N...N (acetonitrile N to ammonia N): 7.00 A
>  
> --r 5 --seed 2 --offset 0
> 15 methanes, 1 acetonitrile, 1 ammonia, 25 atoms -> system_R5_100.pdb
> closest contact between different molecules: 2.87 A
> N...N (acetonitrile N to ammonia N): 7.00 A
>  
> --r 10 --seed 0 --methane explicit
> 18 methanes, 1 acetonitrile, 1 ammonia, 100 atoms -> explicit_test.pdb
> closest contact between different molecules: 0.94 A
> N...N (acetonitrile N to ammonia N): 7.00 A
>  
> R5_100 rebuilt: nearest methane to N 2.92 A (paper 3.0), farthest 6.47 A (paper 6.2)

### Code 46

> import pypdfium2 as pdfium, re
> pdf=pdfium.PdfDocument(host.artifact_path("aaed6795-89b2-4c0d-950a-2b76507cb1ba"))
> for i in range(len(pdf)):
>     t=re.sub(r"\s+"," ",pdf[i].get_textpage().get_text_range())
>     for m in re.finditer(r"1\.5\s*kcal",t):
>         print("SI PDF page",i+1,"|",t[max(0,m.start()-330):m.end()+60]);print()

### Output 46

> SI PDF page 23 | hose flat pocket systems, the difference of the free energy at the transition state versus the ground state rarely surpasses 0.7 kcal/mol. As can be observed in Fig. S13b (sphere radius = 7Å) and S10c (sphere radius = 5Å), as the curvature of the pocket augments, the height of the transition state also increases, reaching up to 1.5 kcal/mol for R5. This observation indicates that, in more closed

### Code 47

> mkdir -p amber && cd amber
> cat > build_system.sh <<'EOF'
> #!/bin/bash
> # Build an Amber topology for one cup system made by place_molecules.py.
> #   bash build_system.sh system_R10_100.pdb R10_100
> # Needs AmberTools: antechamber, parmchk2, tleap (and sqm, which antechamber calls).
> # UNTESTED against a real AmberTools install: check each step's output before moving on.
> set -e
> PDB=$1; TAG=$2
> [ -f "$PDB" ] || { echo "usage: bash build_system.sh system_XXX.pdb TAG"; exit 1; }
> mkdir -p build_$TAG && cd build_$TAG && cp ../$PDB system.pdb
> 
> # 1. split out the two real molecules (the PDB residue names are CCN and NH3)
> for R in CCN NH3; do
>   grep "^ATOM" system.pdb | awk -v r=$R 'substr($0,18,3)==r' > $R.pdb
>   echo END >> $R.pdb
>   echo "$R: $(grep -c ^ATOM $R.pdb) atoms"
> done
> 
> # 2. GAFF atom types + AM1-BCC charges (the paper used RESP; this is a deliberate change)
> antechamber -i CCN.pdb -fi pdb -o ccn.mol2 -fo mol2 -c bcc -nc 0 -at gaff -rn CCN -s 2
> parmchk2 -i ccn.mol2 -f mol2 -o ccn.frcmod -s gaff
> antechamber -i NH3.pdb -fi pdb -o nh3.mol2 -fo mol2 -c bcc -nc 0 -at gaff -rn NH3 -s 2
> parmchk2 -i nh3.mol2 -f mol2 -o nh3.frcmod -s gaff
> 
> # 3. one-site (united-atom) methane: new atom type CM, zero charge.
> #    Lennard-Jones values below are TraPPE-UA methane as I recall them
> #    (sigma 3.73 A, eps/kB 148 K -> Rmin/2 = 2.0934 A, eps = 0.2941 kcal/mol).
> #    VERIFY against the TraPPE paper before trusting them.
> cat > ch4.mol2 <<'MOL'
> @<TRIPOS>MOLECULE
> CH4
>  1 0 1 0 0
> SMALL
> USER_CHARGES
> 
> @<TRIPOS>ATOM
>       1 C1          0.0000    0.0000    0.0000 CM        1 CH4       0.000000
> @<TRIPOS>SUBSTRUCTURE
>      1 CH4         1 TEMP              0 ****  ****    0 ROOT
> MOL
> cat > ch4.frcmod <<'FRC'
> united-atom methane (TraPPE-UA values, verify)
> MASS
> CM 16.043
> 
> BOND
> 
> ANGLE
> 
> DIHE
> 
> IMPROPER
> 
> NONBON
>   CM          2.0934    0.2941
> FRC
> 
> # 4. assemble, add TIP3P water with a 10 A margin (as in the paper), write topology
> cat > leap.in <<'LEAP'
> source leaprc.gaff
> source leaprc.water.tip3p
> loadamberparams ccn.frcmod
> loadamberparams nh3.frcmod
> loadamberparams ch4.frcmod
> CCN = loadmol2 ccn.mol2
> NH3 = loadmol2 nh3.mol2
> CH4 = loadmol2 ch4.mol2
> sys = loadpdb system.pdb
> check sys
> solvateBox sys TIP3PBOX 10.0
> charge sys
> saveamberparm sys system.prmtop system.inpcrd
> savepdb sys system_solvated.pdb
> quit
> LEAP
> tleap -f leap.in > leap.log
> tail -n 15 leap.log
> echo "Done. Look at leap.log for 'Warning' or 'Error' lines, then open system_solvated.pdb."
> EOF
> bash -n build_system.sh && echo "syntax ok"
> # test only the extraction step on the real system PDB
> cp "$(python -c "import sys;print(sys.argv[1])" "$(ls ../system_R10_100.pdb 2>/dev/null || echo none)")" . 2>/dev/null; ls

### Output 47

> syntax ok
> build_system.sh

### Code 48

> import shutil, subprocess, os
> vid="62d73db6-6fec-4dba-a3c1-420c2da2e360"
> os.makedirs("amber",exist_ok=True); shutil.copy(host.artifact_path(vid),"amber/system_R10_100.pdb")
> test='''cd amber
> PDB=system_R10_100.pdb
> for R in CCN NH3; do
>   grep "^ATOM" $PDB | awk -v r=$R 'substr($0,18,3)==r' > $R.test.pdb; echo END >> $R.test.pdb
>   echo "$R: $(grep -c ^ATOM $R.test.pdb) atoms"; cat $R.test.pdb | cut -c1-60
> done
> echo methane residues: $(grep "^ATOM" $PDB | awk 'substr($0,18,3)=="CH4"' | wc -l)
> '''
> print(subprocess.run(["bash","-c",test],capture_output=True,text=True).stdout)

### Output 48

> CCN: 6 atoms
> ATOM     19 N1   CCN A  19      -0.580  -1.307   9.897  1.00
> ATOM     20 C2   CCN A  19      -0.648  -1.459  11.045  1.00
> ATOM     21 C3   CCN A  19      -0.732  -1.649  12.490  1.00
> ATOM     22 H4   CCN A  19      -0.753  -2.716  12.716  1.00
> ATOM     23 H5   CCN A  19      -1.642  -1.181  12.866  1.00
> ATOM     24 H6   CCN A  19       0.135  -1.194  12.969  1.00
> END
> NH3: 4 atoms
> ATOM     25 N1   NH3 A  20      -0.174  -0.392   2.969  1.00
> ATOM     26 H2   NH3 A  20      -0.233  -0.524   3.969  1.00
> ATOM     27 H3   NH3 A  20      -0.994   0.132   2.697  1.00
> ATOM     28 H4   NH3 A  20       0.679   0.119   2.793  1.00
> END
> methane residues: 18

### Code 49

> import os
> os.makedirs("smd",exist_ok=True)
> smd = r'''"""Steered MD of the acetonitrile / NH3 methane-cup model, following Schmidtke et al. 2011 (SI pp. S14-S16).
> 
> Two stages, run in this order:
> 
>   python smd_openmm.py equil --prmtop system.prmtop --inpcrd system.inpcrd --outdir eq --platform CPU --threads 8
>   python smd_openmm.py pull  --prmtop system.prmtop --snapshot eq/snap_00.npz --seed 1 --out work_00.csv --platform CPU --threads 8
> 
> Add --quick to either stage for a short smoke test that prints the speed in ns/day.
> 
> NOT TESTED against a real OpenMM install. Differences from the paper are listed in README_smd.txt.
> """
> import argparse, time, os
> import numpy as np
> import openmm as mm
> import openmm.app as app
> from openmm import unit
> 
> K_PER_KCAL_A2 = 418.4        # kJ/mol/nm^2 per (kcal/mol/A^2)
> KJ_PER_KCAL = 4.184
> KB_KJ = 0.0083144626         # kJ/mol/K
> 
> 
> def make_platform(a):
>     if a.platform == "CPU":
>         return mm.Platform.getPlatformByName("CPU"), {"Threads": str(a.threads)}
>     if a.platform == "CUDA":
>         return mm.Platform.getPlatformByName("CUDA"), {"Precision": "mixed"}
>     return mm.Platform.getPlatformByName(a.platform), {}
> 
> 
> def build_system(prmtop_file, cutoff_A=8.0):
>     top = app.AmberPrmtopFile(prmtop_file)
>     system = top.createSystem(nonbondedMethod=app.PME,
>                               nonbondedCutoff=cutoff_A * unit.angstrom,
>                               constraints=app.HBonds, rigidWater=True)
>     return top, system
> 
> 
> def classify(topology):
>     """Atom indices by residue name. Uses residue and atom NAMES, not elements."""
>     d = dict(cap=[], ccn=[], nh3=[], heavy_dry=[], water_O=[], nitN=None, ammN=None)
>     for res in topology.residues():
>         for at in res.atoms():
>             if res.name in ("WAT", "HOH"):
>                 if at.name.startswith("O"):
>                     d["water_O"].append(at.index)
>                 continue
>             if res.name == "CH4":
>                 d["cap"].append(at.index); d["heavy_dry"].append(at.index)
>             elif res.name == "CCN":
>                 d["ccn"].append(at.index)
>                 if at.name[0] in "CN": d["heavy_dry"].append(at.index)
>                 if at.name == "N1": d["nitN"] = at.index
>             elif res.name == "NH3":
>                 d["nh3"].append(at.index)
>                 if at.name[0] in "CN": d["heavy_dry"].append(at.index)
>                 if at.name == "N1": d["ammN"] = at.index
>     assert len(d["cap"]) > 0 and d["nitN"] is not None and d["ammN"] is not None, \
>         "Could not find residues CH4 / CCN / NH3 with atom N1 in the topology"
>     return d
> 
> 
> def add_position_restraint(system, indices, ref_nm, pname):
>     f = mm.CustomExternalForce(f"0.5*{pname}*((x-x0)^2+(y-y0)^2+(z-z0)^2)")
>     f.addGlobalParameter(pname, 0.0)
>     for p in ("x0", "y0", "z0"):
>         f.addPerParticleParameter(p)
>     for i in indices:
>         f.addParticle(i, [float(ref_nm[i][0]), float(ref_nm[i][1]), float(ref_nm[i][2])])
>     system.addForce(f)
> 
> 
> def box_lengths_nm(state):
>     bv = state.getPeriodicBoxVectors(asNumpy=True).value_in_unit(unit.nanometer)
>     return np.array([bv[0][0], bv[1][1], bv[2][2]])
> 
> 
> def min_image(dv, L):
>     return dv - L * np.round(dv / L)
> 
> 
> # ------------------------------------------------------------------ stage 1
> def cmd_equil(a):
>     os.makedirs(a.outdir, exist_ok=True)
>     top, system = build_system(a.prmtop)
>     crd = app.AmberInpcrdFile(a.inpcrd)
>     ids = classify(top.topology)
>     ref = np.array(crd.positions.value_in_unit(unit.nanometer))
>     add_position_restraint(system, ids["heavy_dry"], ref, "kr")      # all C and N atoms, as in the paper
>     plat, props = make_platform(a)
>     dt = 0.002
>     integ = mm.LangevinMiddleIntegrator(200 * unit.kelvin, 6 / unit.picosecond, dt * unit.picoseconds)
>     integ.setRandomNumberSeed(a.seed)
>     sim = app.Simulation(top.topology, system, integ, plat, props)
>     sim.context.setPositions(crd.positions)
>     if crd.boxVectors is not None:
>         sim.context.setPeriodicBoxVectors(*crd.boxVectors)
> 
>     # minimisation, restraint 100 kcal/mol/A^2 (OpenMM L-BFGS instead of Amber steepest descent)
>     sim.context.setParameter("kr", 100 * K_PER_KCAL_A2)
>     sim.minimizeEnergy(maxIterations=5000)
>     sim.context.setVelocitiesToTemperature(200 * unit.kelvin, a.seed)
>     sim.context.setParameter("kr", 10 * K_PER_KCAL_A2)
> 
>     heat1_ps, heat2_ps = (2.0, 2.5) if a.quick else (20.0, 25.0)
>     prod_ps = 10.0 if a.quick else 1000.0
>     t0 = time.time(); steps_done = 0
> 
>     n = 20                                            # 200 -> 250 K, constant volume
>     per = int(round(heat1_ps / n / dt))
>     for i in range(n):
>         integ.setTemperature((200 + 50 * (i + 1) / n) * unit.kelvin)
>         sim.step(per); steps_done += per
> 
>     system.addForce(mm.MonteCarloBarostat(1 * unit.bar, 250 * unit.kelvin, 25))   # isotropic by default
>     sim.context.reinitialize(preserveState=True)
>     sim.context.setParameter("kr", 10 * K_PER_KCAL_A2)
>     per = int(round(heat2_ps / n / dt))
>     for i in range(n):                                # 250 -> 300 K, constant pressure
>         T = 250 + 50 * (i + 1) / n
>         integ.setTemperature(T * unit.kelvin)
>         sim.context.setParameter(mm.MonteCarloBarostat.Temperature(), T * unit.kelvin)
>         sim.step(per); steps_done += per
> 
>     nsnap = 20                                        # production, 20 evenly spaced snapshots
>     per = int(round(prod_ps / nsnap / dt))
>     for k in range(nsnap):
>         sim.step(per); steps_done += per
>         st = sim.context.getState(getPositions=True, getVelocities=True)
>         np.savez(os.path.join(a.outdir, f"snap_{k:02d}.npz"),
>                  pos=st.getPositions(asNumpy=True).value_in_unit(unit.nanometer),
>                  vel=st.getVelocities(asNumpy=True).value_in_unit(unit.nanometer / unit.picosecond),
>                  box=st.getPeriodicBoxVectors(asNumpy=True).value_in_unit(unit.nanometer))
>         d = (np.array(st.getPositions(asNumpy=True).value_in_unit(unit.nanometer))[ids["ammN"]]
>              - np.array(st.getPositions(asNumpy=True).value_in_unit(unit.nanometer))[ids["nitN"]])
>         print(f"snapshot {k:02d}: N...N = {10*np.linalg.norm(d):.2f} A", flush=True)
>     el = time.time() - t0
>     print(f"speed: {steps_done*dt/1000/(el/86400):.1f} ns/day  ({steps_done*dt:.0f} ps in {el:.0f} s)")
> 
> 
> # ------------------------------------------------------------------ stage 2
> def cmd_pull(a):
>     top, system = build_system(a.prmtop)
>     ids = classify(top.topology)
>     snap = np.load(a.snapshot)
>     pos, vel, box = snap["pos"], snap["vel"], snap["box"]
>     fixed = ids["cap"] + ids["ccn"]                   # binding site held in place (stiff restraint, not mass 0)
>     add_position_restraint(system, fixed, pos, "kfix")
>     r_start, r_end = a.r_start / 10.0, a.r_end / 10.0
>     spring = mm.CustomBondForce("0.5*ksmd*(r-r0)^2")
>     spring.addGlobalParameter("ksmd", a.k * K_PER_KCAL_A2)
>     spring.addGlobalParameter("r0", r_start)
>     spring.addBond(ids["ammN"], ids["nitN"], [])
>     system.addForce(spring)
> 
>     plat, props = make_platform(a)
>     integ = mm.LangevinMiddleIntegrator(300 * unit.kelvin, 6 / unit.picosecond, a.dt * unit.picoseconds)
>     integ.setRandomNumberSeed(a.seed)
>     sim = app.Simulation(top.topology, system, integ, plat, props)
>     sim.context.setPeriodicBoxVectors(*box)
>     sim.context.setPositions(pos)
>     sim.context.setVelocities(vel)
>     sim.context.setParameter("kfix", 1000 * K_PER_KCAL_A2)
> 
>     ps = 20.0 if a.quick else a.ps
>     nsteps = int(round(ps / a.dt))
>     chunk = a.chunk
>     nchunks = nsteps // chunk
>     k = a.k * K_PER_KCAL_A2
>     W = 0.0                                           # kJ/mol
>     rows = []
>     wO = np.array(ids["water_O"])
>     t0 = time.time()
>     for c in range(nchunks):
>         r0_old = r_start + (r_end - r_start) * c / nchunks
>         r0_new = r_start + (r_end - r_start) * (c + 1) / nchunks
>         st = sim.context.getState(getPositions=True)
>         x = st.getPositions(asNumpy=True).value_in_unit(unit.nanometer)
>         r = np.linalg.norm(x[ids["ammN"]] - x[ids["nitN"]])
>         # work of moving the spring centre at fixed configuration (exact for Jarzynski)
>         W += 0.5 * k * ((r - r0_new) ** 2 - (r - r0_old) ** 2)
>         sim.context.setParameter("r0", r0_new)
>         if c % a.record_every == 0:
>             L = box_lengths_nm(st)
>             dv = min_image(x[wO] - x[ids["nitN"]], L)
>             nwat = int(np.sum(np.linalg.norm(dv, axis=1) < 0.34))
>             rows.append((10 * r0_old, W / KJ_PER_KCAL, 10 * r, nwat))
>         sim.step(chunk)
>     st = sim.context.getState(getPositions=True)
>     x = st.getPositions(asNumpy=True).value_in_unit(unit.nanometer)
>     r = np.linalg.norm(x[ids["ammN"]] - x[ids["nitN"]])
>     rows.append((10 * r_end, W / KJ_PER_KCAL, 10 * r, -1))
>     np.savetxt(a.out, np.array(rows), delimiter=",", header="r0_A,work_kcal,r_A,n_water_3p4A",
>                comments="", fmt=["%.4f", "%.4f", "%.4f", "%d"])
>     el = time.time() - t0
>     print(f"wrote {a.out}: {len(rows)} rows, final work {W/KJ_PER_KCAL:.2f} kcal/mol")
>     print(f"speed: {nchunks*chunk*a.dt/1000/(el/86400):.1f} ns/day  ({nchunks*chunk*a.dt:.0f} ps in {el:.0f} s)")
> 
> 
> def main():
>     p = argparse.ArgumentParser()
>     sub = p.add_subparsers(dest="cmd", required=True)
>     for name in ("equil", "pull"):
>         s = sub.add_parser(name)
>         s.add_argument("--prmtop", required=True)
>         s.add_argument("--platform", default="CPU", choices=["CPU", "CUDA", "OpenCL", "Reference"])
>         s.add_argument("--threads", type=int, default=8)
>         s.add_argument("--seed", type=int, default=1)
>         s.add_argument("--quick", action="store_true", help="short smoke test")
>     e = sub.choices["equil"]
>     e.add_argument("--inpcrd", required=True); e.add_argument("--outdir", default="eq")
>     q = sub.choices["pull"]
>     q.add_argument("--snapshot", required=True); q.add_argument("--out", default="work.csv")
>     q.add_argument("--ps", type=float, default=1000.0, help="pull length in ps (paper: 1000)")
>     q.add_argument("--r-start", dest="r_start", type=float, default=7.0)
>     q.add_argument("--r-end", dest="r_end", type=float, default=2.5)
>     q.add_argument("--k", type=float, default=5000.0, help="kcal/mol/A^2 (paper: 5000)")
>     q.add_argument("--dt", type=float, default=0.001, help="ps; 1 fs because the spring is very stiff")
>     q.add_argument("--chunk", type=int, default=100, help="MD steps between spring-centre updates")
>     q.add_argument("--record-every", dest="record_every", type=int, default=10)
>     a = p.parse_args()
>     {"equil": cmd_equil, "pull": cmd_pull}[a.cmd](a)
> 
> 
> if __name__ == "__main__":
>     main()
> '''
> open("smd/smd_openmm.py","w").write(smd)
> 
> jar = r'''"""Jarzynski free-energy profile with bootstrap error bars, from the work_*.csv files written by smd_openmm.py pull.
> 
>     python jarzynski.py work_*.csv --out profile --label R10_100
> 
> Writes <out>.csv and <out>.png. The profile is plotted against the spring centre r0 (the moving restraint position).
> Bootstrap follows the SI: 500 random half-sets of the runs (N/2 runs each, without replacement).
> """
> import argparse, sys
> import numpy as np
> 
> KB = 0.0019872041   # kcal/mol/K
> 
> 
> def load(files):
>     arrs = [np.genfromtxt(f, delimiter=",", skip_header=1) for f in files]
>     n = min(len(a) for a in arrs)
>     arrs = [a[:n] for a in arrs]
>     r0 = arrs[0][:, 0]
>     for a in arrs:
>         assert np.allclose(a[:, 0], r0), "runs have different r0 grids"
>     W = np.stack([a[:, 1] for a in arrs])            # runs x points
>     water = np.stack([a[:, 3] for a in arrs]).astype(float)
>     return r0, W, water
> 
> 
> def jarzynski(W, kT):
>     """dG(r0) = -kT ln < exp(-W/kT) >, computed stably. W: runs x points."""
>     a = -W / kT
>     m = a.max(axis=0)
>     return -kT * (m + np.log(np.mean(np.exp(a - m), axis=0)))
> 
> 
> def weighted_mean(W, X, kT):
>     """Boltzmann-weighted mean of X (SI Eq. 7-8)."""
>     a = -W / kT
>     a = a - a.max(axis=0)
>     F = np.exp(a); F /= F.sum(axis=0)
>     return (F * X).sum(axis=0)
> 
> 
> def barrier(r0, G):
>     """Bound-state minimum, then the highest point at larger r0 (between bound and unbound). Returns (barrier, r_ts, r_min)."""
>     i_min = int(np.argmin(G))
>     if i_min == 0:
>         return 0.0, float("nan"), float(r0[0])
>     # r0 runs from large (unbound) to small (bound), so points before i_min lie at larger r0
>     j = int(np.argmax(G[:i_min + 1]))
>     return float(G[j] - G[i_min]), float(r0[j]), float(r0[i_min])
> 
> 
> def analyse(r0, W, water, T=300.0, nboot=500, seed=0):
>     kT = KB * T
>     G = jarzynski(W, kT)
>     rng = np.random.default_rng(seed)
>     N = W.shape[0]
>     boots, bar, pos = [], [], []
>     for _ in range(nboot):
>         idx = rng.choice(N, size=max(2, N // 2), replace=False)
>         g = jarzynski(W[idx], kT); boots.append(g)
>         b, rts, _ = barrier(r0, g); bar.append(b); pos.append(rts)
>     boots = np.array(boots)
>     return dict(G=G, G_mean=boots.mean(0), G_sd=boots.std(0),
>                 barrier_mean=float(np.mean(bar)), barrier_sd=float(np.std(bar)),
>                 ts_pos_mean=float(np.nanmean(pos)), ts_pos_sd=float(np.nanstd(pos)),
>                 dissipation=float(W[:, -1].mean() - G[-1]),
>                 water=weighted_mean(W, water, kT) if (water >= 0).all() else None)
> 
> 
> def main():
>     p = argparse.ArgumentParser()
>     p.add_argument("files", nargs="+")
>     p.add_argument("--out", default="profile")
>     p.add_argument("--label", default="")
>     p.add_argument("--T", type=float, default=300.0)
>     a = p.parse_args()
>     r0, W, water = load(a.files)
>     res = analyse(r0, W, water, T=a.T)
>     N = W.shape[0]
>     print(f"{N} runs, {len(r0)} points per run")
>     print(f"free energy at r0={r0[-1]:.2f} A (end of pull): {res['G_mean'][-1]:.2f} +/- {res['G_sd'][-1]:.2f} kcal/mol")
>     print(f"barrier (max minus bound minimum): {res['barrier_mean']:.2f} +/- {res['barrier_sd']:.2f} kcal/mol")
>     print(f"barrier position r0: {res['ts_pos_mean']:.2f} +/- {res['ts_pos_sd']:.2f} A")
>     print(f"mean dissipated work at the end: {res['dissipation']:.2f} kcal/mol "
>           f"(if this is much larger than ~kT=0.6, the Jarzynski estimate is biased: pull slower or run more)")
>     if N < 10:
>         print("WARNING: fewer than 10 runs; the error bars are not reliable.")
>     cols = [r0, res["G_mean"], res["G_sd"]] + ([res["water"]] if res["water"] is not None else [])
>     hdr = "r0_A,dG_kcal,sd_kcal" + (",waters_within_3p4A" if res["water"] is not None else "")
>     np.savetxt(a.out + ".csv", np.column_stack(cols), delimiter=",", header=hdr, comments="", fmt="%.4f")
>     import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
>     fig, ax = plt.subplots(figsize=(5.5, 3.8))
>     ax.plot(r0, res["G_mean"], color="#1f77b4")
>     ax.fill_between(r0, res["G_mean"] - res["G_sd"], res["G_mean"] + res["G_sd"], color="#1f77b4", alpha=0.25)
>     ax.invert_xaxis(); ax.set_xlabel("spring centre r0 (A), N...N distance"); ax.set_ylabel("free energy (kcal/mol)")
>     ax.set_title(f"{a.label} ({N} runs; barrier {res['barrier_mean']:.2f} +/- {res['barrier_sd']:.2f})", fontsize=9)
>     fig.tight_layout(); fig.savefig(a.out + ".png", dpi=200)
>     print("wrote", a.out + ".csv and", a.out + ".png")
> 
> 
> if __name__ == "__main__":
>     main()
> '''
> open("smd/jarzynski.py","w").write(jar)
> import py_compile
> for f in ("smd/smd_openmm.py","smd/jarzynski.py"):
>     py_compile.compile(f,doraise=True); print("compiles:",f)

### Output 49

> compiles: smd/smd_openmm.py
> compiles: smd/jarzynski.py

### Code 50

> import sys, os, numpy as np, tempfile
> sys.path.insert(0,"smd"); import importlib, jarzynski as J; importlib.reload(J)
> kT=J.KB*300
> r0=np.linspace(7.0,2.5,451)
> # known free-energy profile: small hump near 4.2 A, well at 3.2 A
> G_true=0.8*np.exp(-((r0-4.2)/0.5)**2) - 1.5*np.exp(-((r0-3.2)/0.5)**2)
> G_true=G_true-G_true[0]
> rng=np.random.default_rng(1); sig=0.6
> # Gaussian work noise, constant offset per run: exact answer is G_true - sig^2/(2kT) (a constant), barrier unchanged
> for N in (20,400):
>     W=G_true[None,:]+sig*rng.normal(size=(N,1))*np.ones((1,len(r0)))
>     W-= W[:,[0]]*0      # W(start)=0 is enforced below
>     W=W-W[:,[0]]+0      # every run starts at zero work
>     # re-add the per-run dissipation growing with progress, so W(start)=0 but ends offset
>     z=rng.normal(size=(N,1)); prog=(7.0-r0)/4.5
>     W=G_true[None,:]+sig*z*prog[None,:]
>     res=J.analyse(r0,W,-np.ones_like(W),nboot=500)
>     expected=G_true-0.5*(sig*prog)**2/kT      # Jarzynski of Gaussian work
>     b_true,rts_true,_=J.barrier(r0,expected)
>     print(f"N={N}: max |G_mean - expected| = {np.max(np.abs(res['G']-expected)):.2f} kcal/mol | barrier from expected profile {b_true:.2f} @ {rts_true:.2f} A | "
>           f"recovered {res['barrier_mean']:.2f} +/- {res['barrier_sd']:.2f} @ {res['ts_pos_mean']:.2f} A")
> # stable evaluation check with huge work values
> Wbig=np.array([[0,300.0],[0,310.0]]); print("no overflow:",np.isfinite(J.jarzynski(Wbig,kT)).all())
> # CSV round trip
> d=tempfile.mkdtemp()
> for i in range(4):
>     np.savetxt(f"{d}/w{i}.csv",np.column_stack([r0,W[i],np.full_like(r0,3),np.full_like(r0,2)]),delimiter=",",header="r0_A,work_kcal,r_A,n",comments="")
> r0b,Wb,wat=J.load([f"{d}/w{i}.csv" for i in range(4)]); print("load shapes",Wb.shape,wat.shape, "grid ok",np.allclose(r0b,r0))
> # discrete-work formula: moving a harmonic centre in tiny jumps at fixed r equals integral of -k(r-r0) dr0
> k=5000*418.4; r=0.35; a0,a1=0.70,0.25; n=2000
> r0s=np.linspace(a0,a1,n+1); Wd=sum(0.5*k*((r-r0s[i+1])**2-(r-r0s[i])**2) for i in range(n))
> print("discrete work check (r frozen):",round(Wd,2),"vs analytic",round(0.5*k*((r-a1)**2-(r-a0)**2),2),"kJ/mol")

### Output 50

> N=20: max |G_mean - expected| = 0.16 kcal/mol | barrier from expected profile 2.36 @ 4.24 A | recovered 2.40 +/- 0.07 @ 4.24 A
> N=400: max |G_mean - expected| = 0.08 kcal/mol | barrier from expected profile 2.36 @ 4.24 A | recovered 2.39 +/- 0.01 @ 4.24 A
> no overflow: True
> load shapes (4, 451) (4, 451) grid ok True
> discrete work check (r frozen): -117675.0 vs analytic -117675.0 kJ/mol

### Code 51

> readme = """README_smd.txt  (UNTESTED against a real OpenMM install; only syntax and the analysis maths were tested)
> 
> Order of work
>   1. place_molecules.py  -> system_R10_100.pdb            (done earlier)
>   2. build_system.sh     -> system.prmtop / system.inpcrd (Amber tools, antechamber + tleap)
>   3. smd_openmm.py equil -> eq/snap_00.npz ... snap_19.npz
>   4. smd_openmm.py pull  -> work_XX.csv (one per snapshot)
>   5. jarzynski.py        -> profile.csv / profile.png
> 
> Smoke test first (about a minute on CPUs, prints ns/day):
>   python smd_openmm.py equil --prmtop system.prmtop --inpcrd system.inpcrd --outdir eq_test --quick --platform CPU --threads 8
>   python smd_openmm.py pull  --prmtop system.prmtop --snapshot eq_test/snap_00.npz --out work_test.csv --quick --platform CPU --threads 8
> 
> Paper protocol (SI p. S16) and what this code does
>   same : minimise (restraint 100 kcal/mol/A^2 on C and N), 20 ps heating 200->250 K (NVT), 25 ps heating to 300 K (NPT),
>          1 ns production with C and N restrained at 10, 20 snapshots, then 20 pulls from 7.0 to 2.5 A on the N...N distance,
>          spring 5000 kcal/mol/A^2, Langevin collision frequency 6 /ps, TIP3P water.
>   differs (deliberate or forced):
>    - Engine OpenMM, not Amber 9. Check the force field with a one-point energy comparison against sander before trusting results.
>    - Minimiser is OpenMM L-BFGS, not Amber steepest descent.
>    - Charges AM1-BCC and GAFF types (paper: RESP, hand-assigned vdW types). Methane is a one-site sphere, LJ values to be verified.
>    - The binding site (methanes + acetonitrile) is held by a stiff restraint (1000 kcal/mol/A^2), not frozen.
>    - The pulls run at constant volume (NVT) from the equilibrated box; the paper used NPT.
>    - Time step 1 fs in the pulls (the 5000 kcal/mol/A^2 spring is very stiff); 2 fs in equilibration.
>    - Nonbonded cutoff 8 A with PME (the paper does not state it).
>    - Profiles are plotted against the spring centre r0, not the measured distance (equal for a stiff spring).
> Targets from the SI (p. S23) to compare with: barrier position about 4.0 A (R10_100), 4.3 A (R7_100), 5.0 A (R5_100);
>   barrier rarely above 0.7 kcal/mol for the flat 10 A cap, up to 1.5 kcal/mol for R5. These are values from a force field
>   that differs from ours, so look for the pattern (barrier present when buried, absent when exposed), not exact numbers.
> """
> open("smd/README_smd.txt","w").write(readme)

### Code 52

> import os
> os.makedirs("amber_smd",exist_ok=True)
> MASK="'(:CH4,CCN,NH3)&(@C*,N*)'"
> files={}
> files["min.in"]=f"""minimisation, all C and N atoms of the solute restrained (100 kcal/mol/A^2)
>  &cntrl
>   imin=1, maxcyc=5000, ncyc=2500,
>   ntb=1, cut=8.0,
>   ntr=1, restraint_wt=100.0, restraintmask={MASK},
>   ntpr=500,
>  /
> """
> files["heat1.in"]=f"""heating 200 -> 250 K, 20 ps, constant volume, restraint 10 kcal/mol/A^2
>  &cntrl
>   imin=0, irest=0, ntx=1, nstlim=10000, dt=0.002,
>   ntc=2, ntf=2, cut=8.0, ntb=1,
>   ntt=3, gamma_ln=6.0, ig=-1, tempi=200.0, temp0=250.0,
>   ntr=1, restraint_wt=10.0, restraintmask={MASK},
>   ntpr=500, ntwr=10000, nmropt=1,
>  /
>  &wt type='TEMP0', istep1=0, istep2=10000, value1=200.0, value2=250.0 /
>  &wt type='END' /
> """
> files["heat2.in"]=f"""heating 250 -> 300 K, 25 ps, constant pressure, restraint 10 kcal/mol/A^2
>  &cntrl
>   imin=0, irest=1, ntx=5, nstlim=12500, dt=0.002,
>   ntc=2, ntf=2, cut=8.0, ntb=2, ntp=1, pres0=1.0, taup=2.0,
>   ntt=3, gamma_ln=6.0, ig=-1, temp0=300.0,
>   ntr=1, restraint_wt=10.0, restraintmask={MASK},
>   ntpr=500, ntwr=12500, nmropt=1,
>  /
>  &wt type='TEMP0', istep1=0, istep2=12500, value1=250.0, value2=300.0 /
>  &wt type='END' /
> """
> files["prod.in"]=f"""production segment, 50 ps (run 20 times = 1 ns), 300 K, constant pressure, restraint 10 kcal/mol/A^2
>  &cntrl
>   imin=0, irest=1, ntx=5, nstlim=25000, dt=0.002,
>   ntc=2, ntf=2, cut=8.0, ntb=2, ntp=1, pres0=1.0, taup=2.0,
>   ntt=3, gamma_ln=6.0, ig=-1, temp0=300.0,
>   ntr=1, restraint_wt=10.0, restraintmask={MASK},
>   ntpr=2500, ntwr=25000,
>  /
> """
> files["pull.in"]="""steered MD: NH3 N pulled from 7.0 to 2.5 A (Jarzynski), binding site held by restraint
>  &cntrl
>   imin=0, irest=1, ntx=5, nstlim=1000000, dt=0.001,
>   ntc=2, ntf=2, cut=8.0, ntb=2, ntp=1, pres0=1.0, taup=2.0,
>   ntt=3, gamma_ln=6.0, ig=-1, temp0=300.0,
>   ntr=1, restraint_wt=100.0, restraintmask=':CH4,CCN',
>   ntpr=10000, ntwr=1000000,
>   jar=1,
>  /
>  &wt type='DUMPFREQ', istep1=1000 /
>  &wt type='END' /
> DISANG=dist.RST
> DUMPAVE=work.dat
> LISTIN=POUT
> LISTOUT=POUT
> """
> files["run_equil.sh"]=r"""#!/bin/bash
> # Minimise, heat, and run 1 ns of production as 20 segments of 50 ps. Each segment's restart file is one SMD starting point.
> #   bash run_equil.sh                       (serial sander)
> #   SANDER="mpirun -np 8 sander.MPI" bash run_equil.sh
> # Needs system.prmtop and system.inpcrd (from build_system.sh) in this folder.
> set -e
> SANDER=${SANDER:-sander}
> P=system.prmtop; C=system.inpcrd
> [ -f $P ] && [ -f $C ] || { echo "need $P and $C here"; exit 1; }
> $SANDER -O -i min.in   -o min.out   -p $P -c $C         -r min.rst7   -ref $C
> $SANDER -O -i heat1.in -o heat1.out -p $P -c min.rst7   -r heat1.rst7 -ref min.rst7
> $SANDER -O -i heat2.in -o heat2.out -p $P -c heat1.rst7 -r heat2.rst7 -ref heat1.rst7
> prev=heat2.rst7
> for i in $(seq -w 1 20); do
>   $SANDER -O -i prod.in -o prod_$i.out -p $P -c $prev -r prod_$i.rst7 -ref heat2.rst7
>   prev=prod_$i.rst7
>   echo "segment $i done"
> done
> echo "equilibration done: prod_01.rst7 ... prod_20.rst7"
> """
> files["run_pull.sh"]=r"""#!/bin/bash
> # One steered-MD pull from snapshot prod_NN.rst7:   bash run_pull.sh 3
> # Needs system.prmtop, system_solvated.pdb (from build_system.sh) and prod_NN.rst7 in this folder.
> set -e
> SANDER=${SANDER:-sander}
> ID=$(printf %02d $1)
> P=system.prmtop; PDB=system_solvated.pdb; START=prod_$ID.rst7
> [ -f $START ] || { echo "missing $START"; exit 1; }
> NSTEPS=$(grep -o 'nstlim=[0-9]*' pull.in | cut -d= -f2)
> # atom numbers of the nitrile N and the ammonia N, read from the solvated PDB
> NIT=$(awk '/^ATOM|^HETATM/ && substr($0,18,3)=="CCN" && substr($0,13,4)~/N1/ {print substr($0,7,5)+0; exit}' $PDB)
> AMM=$(awk '/^ATOM|^HETATM/ && substr($0,18,3)=="NH3" && substr($0,13,4)~/N1/ {print substr($0,7,5)+0; exit}' $PDB)
> [ -n "$NIT" ] && [ -n "$AMM" ] || { echo "could not find N1 of CCN / NH3 in $PDB"; exit 1; }
> echo "nitrile N = atom $NIT, ammonia N = atom $AMM, steps = $NSTEPS"
> mkdir -p pull_$ID
> cat > pull_$ID/dist.RST <<EOF
> &rst
>   iat=$NIT,$AMM,
>   r1=0.0, r2=7.0, r3=7.0, r4=50.0,
>   r1a=0.0, r2a=2.5, r3a=2.5, r4a=50.0,
>   rk2=5000.0, rk3=5000.0,
>   nstep1=0, nstep2=$NSTEPS,
> /
> EOF
> cp pull.in pull_$ID/pull.in
> cd pull_$ID
> $SANDER -O -i pull.in -o pull.out -p ../$P -c ../$START -r pull.rst7 -ref ../$START
> echo "pull $ID done: pull_$ID/work.dat"
> """
> files["qsub_pull.sh"]=r"""#!/bin/bash
> # Grid Engine array job: 20 independent pulls, one core each.   qsub qsub_pull.sh
> # Check the queue and parallel-environment names against your cluster (qconf -sql, qconf -spl).
> #$ -N smd_pull
> #$ -cwd
> #$ -q iqtc09.q
> #$ -pe smp 1
> #$ -t 1-20
> #$ -j y
> bash run_pull.sh $SGE_TASK_ID
> """
> files["dump2csv.py"]=r"""\"\"\"Convert sander's DUMPAVE work files (columns: target distance, actual distance, force, work) for jarzynski.py.
> 
>     python dump2csv.py pull_*/work.dat      # writes pull_XX/work.dat.csv next to each input
>     python jarzynski.py pull_*/work.dat.csv --out profile --label R10_100
> \"\"\"
> import sys, numpy as np
> 
> def parse(path):
>     rows = []
>     for line in open(path):
>         t = line.split()
>         if len(t) < 4: continue
>         try: rows.append([float(x) for x in t[:4]])
>         except ValueError: continue
>     return np.array(rows)
> 
> for f in sys.argv[1:]:
>     a = parse(f)
>     if len(a) < 10:
>         print(f"{f}: only {len(a)} data rows, skipped"); continue
>     out = np.column_stack([a[:, 0], a[:, 3], a[:, 1], np.full(len(a), -1)])
>     np.savetxt(f + ".csv", out, delimiter=",", header="r0_A,work_kcal,r_A,n_water_3p4A", comments="", fmt=["%.4f", "%.4f", "%.4f", "%d"])
>     mono = bool(np.all(np.diff(a[:, 0]) <= 1e-9))
>     print(f"{f}: {len(a)} rows, target {a[0,0]:.2f} -> {a[-1,0]:.2f} A, first work {a[0,3]:.2f}, final work {a[-1,3]:.2f} kcal/mol, target decreasing: {mono}")
>     if abs(a[0, 3]) > 0.5: print("   WARNING: work at the start is not ~0; check whether the work column is cumulative.")
> """
> files["dump2csv.py"]=files["dump2csv.py"].replace('\\"\\"\\"','"""')
> for k,v in files.items(): open(f"amber_smd/{k}","w").write(v)
> import py_compile; py_compile.compile("amber_smd/dump2csv.py",doraise=True)
> print(sorted(os.listdir("amber_smd")))

### Output 52

> ['__pycache__', 'dump2csv.py', 'heat1.in', 'heat2.in', 'min.in', 'prod.in', 'pull.in', 'qsub_pull.sh', 'run_equil.sh', 'run_pull.sh']

### Code 53

> set -e
> rm -rf dry && mkdir dry && cp amber_smd/* dry/ 2>/dev/null; cd dry; rm -rf __pycache__
> for f in run_equil.sh run_pull.sh qsub_pull.sh; do bash -n $f && echo "syntax ok: $f"; done
> # fake sander: records its arguments, creates the -o and -r files, and writes a synthetic work.dat for pull runs
> cat > fake_sander <<'EOF'
> #!/bin/bash
> echo "$@" >> calls.log
> while [ $# -gt 0 ]; do case $1 in -o) O=$2; shift;; -r) R=$2; shift;; -i) I=$2; shift;; esac; shift; done
> touch "$O" "$R"
> if [ "$I" = "pull.in" ]; then
>   python3 - <<'PY'
> import numpy as np, random
> n=1000; r0=np.linspace(7.0,2.5,n+1)[1:]; w=np.cumsum(np.random.normal(-0.002,0.02,n))
> with open("work.dat","w") as f:
>     for a,b in zip(r0,w): f.write(f"{a:10.4f} {a+0.01:10.4f} {1.0:10.4f} {b:10.4f}\n")
> PY
> fi
> EOF
> chmod +x fake_sander
> touch system.prmtop system.inpcrd
> python3 - <<'PY'
> import subprocess,os,sys
> # fake solvated PDB in tleap-style columns, built from the real system PDB
> src=[l for l in open("../system_R10_100.pdb") if l.startswith("ATOM")]
> open("system_solvated.pdb","w").write("".join(src)+"END\n")
> PY
> SANDER=./fake_sander bash run_equil.sh | tail -2
> echo "--- sander call chain (first 4 and last):"; sed -n '1,4p;$p' calls.log | cut -c1-120
> SANDER=./fake_sander bash run_pull.sh 3 | tail -3
> echo "--- dist.RST written:"; cat pull_03/dist.RST
> SANDER=./fake_sander bash run_pull.sh 7 > /dev/null; SANDER=./fake_sander bash run_pull.sh 12 > /dev/null
> python3 dump2csv.py pull_*/work.dat
> python3 jarzynski.py pull_*/work.dat.csv --out prof --label fake 2>&1 | head -9
> ls

### Code 54

> rm -rf dry && mkdir dry && rm -rf amber_smd/__pycache__
> cp amber_smd/* dry/ && cp smd/jarzynski.py dry/ && cp system_R10_100.pdb dry/ 2>/dev/null || cp amber/system_R10_100.pdb dry/
> cd dry
> for f in run_equil.sh run_pull.sh qsub_pull.sh; do bash -n $f && echo "syntax ok: $f"; done
> cat > fake_sander <<'EOF'
> #!/bin/bash
> echo "$@" >> calls.log
> while [ $# -gt 0 ]; do case $1 in -o) O=$2; shift;; -r) R=$2; shift;; -i) I=$2; shift;; esac; shift; done
> touch "$O" "$R"
> if [ "$I" = "pull.in" ]; then
> python3 - <<'PY'
> import numpy as np
> n=1000; r0=np.linspace(7.0,2.5,n+1)[1:]; w=np.cumsum(np.random.normal(-0.002,0.02,n))
> with open("work.dat","w") as f:
>     for a,b in zip(r0,w): f.write(f"{a:10.4f} {a+0.01:10.4f} {1.0:10.4f} {b:10.4f}\n")
> PY
> fi
> EOF
> chmod +x fake_sander
> touch system.prmtop system.inpcrd
> grep "^ATOM" system_R10_100.pdb > system_solvated.pdb; echo END >> system_solvated.pdb
> SANDER=./fake_sander bash run_equil.sh | tail -2
> echo "--- sander call chain (first 4 and last):"; sed -n '1,4p;$p' calls.log | cut -c1-125
> SANDER=./fake_sander bash run_pull.sh 3 | tail -3
> echo "--- dist.RST written:"; cat pull_03/dist.RST
> SANDER=./fake_sander bash run_pull.sh 7 > /dev/null; SANDER=./fake_sander bash run_pull.sh 12 > /dev/null
> python3 dump2csv.py pull_*/work.dat
> python3 jarzynski.py pull_*/work.dat.csv --out prof --label fake 2>&1 | head -8

### Output 54

> syntax ok: run_equil.sh
> syntax ok: run_pull.sh
> syntax ok: qsub_pull.sh
> segment 20 done
> equilibration done: prod_01.rst7 ... prod_20.rst7
> --- sander call chain (first 4 and last):
> -O -i min.in -o min.out -p system.prmtop -c system.inpcrd -r min.rst7 -ref system.inpcrd
> -O -i heat1.in -o heat1.out -p system.prmtop -c min.rst7 -r heat1.rst7 -ref min.rst7
> -O -i heat2.in -o heat2.out -p system.prmtop -c heat1.rst7 -r heat2.rst7 -ref heat1.rst7
> -O -i prod.in -o prod_01.out -p system.prmtop -c heat2.rst7 -r prod_01.rst7 -ref heat2.rst7
> -O -i prod.in -o prod_20.out -p system.prmtop -c prod_19.rst7 -r prod_20.rst7 -ref heat2.rst7
> could not find N1 of CCN / NH3 in system_solvated.pdb
> --- dist.RST written:
> Traceback (most recent call last):
>   File "./dry/jarzynski.py", line 101, in <module>
>     main()
>   File "./dry/jarzynski.py", line 76, in main
>     r0, W, water = load(a.files)
>                    ^^^^^^^^^^^^^
>   File "./dry/jarzynski.py", line 15, in load
>     arrs = [np.genfromtxt(f, delimiter=",", skip_header=1) for f in files]
> 
> cp: amber/system_R10_100.pdb: No such file or directory
> grep: system_R10_100.pdb: No such file or directory
> cat: pull_03/dist.RST: No such file or directory
> Traceback (most recent call last):
>   File "./dry/dump2csv.py", line 18, in <module>
>     a = parse(f)
>         ^^^^^^^^
>   File "./dry/dump2csv.py", line 10, in parse
>     for line in open(path):
>                 ^^^^^^^^^^
> FileNotFoundError: [Errno 2] No such file or directory: 'pull_*/work.dat'

### Code 55

> import shutil
> shutil.copy(host.artifact_path("62d73db6-6fec-4dba-a3c1-420c2da2e360"),"dry/system_R10_100.pdb")
> print(open("dry/system_R10_100.pdb").read().count("ATOM"))

### Output 55

> 28

### Code 56

> cd dry
> grep "^ATOM" system_R10_100.pdb > system_solvated.pdb; echo END >> system_solvated.pdb
> SANDER=./fake_sander bash run_pull.sh 3 | tail -3
> echo "--- dist.RST written:"; cat pull_03/dist.RST
> for i in 7 12 15; do SANDER=./fake_sander bash run_pull.sh $i > /dev/null; done
> python3 dump2csv.py pull_*/work.dat
> python3 jarzynski.py pull_*/work.dat.csv --out prof --label fake 2>&1 | head -8
> echo "--- atoms 19 and 25 in the PDB are:"; sed -n '19p;25p' system_R10_100.pdb | cut -c1-30

### Output 56

> nitrile N = atom 19, ammonia N = atom 25, steps = 1000000
> --- dist.RST written:
> &rst
>   iat=19,25,
>   r1=0.0, r2=7.0, r3=7.0, r4=50.0,
>   r1a=0.0, r2a=2.5, r3a=2.5, r4a=50.0,
>   rk2=5000.0, rk3=5000.0,
>   nstep1=0, nstep2=1000000,
> /
> Traceback (most recent call last):
>   File "./dry/jarzynski.py", line 101, in <module>
>     main()
>   File "./dry/jarzynski.py", line 76, in main
>     r0, W, water = load(a.files)
>                    ^^^^^^^^^^^^^
>   File "./dry/jarzynski.py", line 15, in load
>     arrs = [np.genfromtxt(f, delimiter=",", skip_header=1) for f in files]
> --- atoms 19 and 25 in the PDB are:
> ATOM     19 N1   CCN A  19    
> ATOM     25 N1   NH3 A  20    
> 
> run_pull.sh: line 27: ./fake_sander: No such file or directory
> run_pull.sh: line 27: ./fake_sander: No such file or directory
> run_pull.sh: line 27: ./fake_sander: No such file or directory
> run_pull.sh: line 27: ./fake_sander: No such file or directory
> Traceback (most recent call last):
>   File "./dry/dump2csv.py", line 18, in <module>
>     a = parse(f)
>         ^^^^^^^^
>   File "./dry/dump2csv.py", line 10, in parse
>     for line in open(path):
>                 ^^^^^^^^^^
> FileNotFoundError: [Errno 2] No such file or directory: 'pull_*/work.dat'

### Code 57

> cd dry; rm -rf pull_*
> FS=$(pwd)/fake_sander
> for i in 3 7 12 15; do SANDER=$FS bash run_pull.sh $i > /dev/null; done
> ls pull_03
> python3 dump2csv.py pull_*/work.dat
> python3 jarzynski.py pull_*/work.dat.csv --out prof --label fake 2>&1 | head -8
> ls prof.*

### Output 57

> calls.log
> dist.RST
> pull.in
> pull.out
> pull.rst7
> work.dat
> pull_03/work.dat: 1000 rows, target 7.00 -> 2.50 A, first work -0.01, final work -2.03 kcal/mol, target decreasing: True
> pull_07/work.dat: 1000 rows, target 7.00 -> 2.50 A, first work -0.00, final work -2.48 kcal/mol, target decreasing: True
> pull_12/work.dat: 1000 rows, target 7.00 -> 2.50 A, first work 0.02, final work -3.24 kcal/mol, target decreasing: True
> pull_15/work.dat: 1000 rows, target 7.00 -> 2.50 A, first work -0.04, final work -2.15 kcal/mol, target decreasing: True
> Matplotlib is building the font cache; this may take a moment.
> 4 runs, 1000 points per run
> free energy at r0=2.50 A (end of pull): -2.60 +/- 0.34 kcal/mol
> barrier (max minus bound minimum): 2.72 +/- 0.43 kcal/mol
> barrier position r0: 6.93 +/- 0.02 A
> mean dissipated work at the end: 0.21 kcal/mol (if this is much larger than ~kT=0.6, the Jarzynski estimate is biased: pull slower or run more)
> WARNING: fewer than 10 runs; the error bars are not reliable.
> wrote prof.csv and prof.png
> prof.csv
> prof.png

### Code 58

> s=open("smd/jarzynski.py").read()
> old_start=s.index("def barrier(")
> old_end=s.index("def analyse(")
> new_barrier='''def smooth(G, w=15):
>     """Moving average over w points (edges handled by shrinking the window)."""
>     k = np.ones(w) / w
>     num = np.convolve(G, k, mode="same")
>     den = np.convolve(np.ones_like(G), k, mode="same")
>     return num / den
> 
> 
> def barrier(r0, G, min_prominence=0.15, w=15):
>     """Barrier = height of a real peak between the unbound end and the bound minimum, above that minimum.
>     A real peak must be an interior local maximum of the smoothed profile with prominence >= min_prominence (kcal/mol);
>     a profile that just slopes down towards the bound state has NO barrier (returns 0.0, nan).
>     Returns (barrier, r_ts, r_min). r0 runs from large (unbound) to small (bound)."""
>     from scipy.signal import find_peaks
>     Gs = smooth(G, w)
>     i_min = int(np.argmin(Gs))
>     if i_min < 3:
>         return 0.0, float("nan"), float(r0[i_min])
>     peaks, props = find_peaks(Gs[:i_min + 1], prominence=min_prominence)
>     if len(peaks) == 0:
>         return 0.0, float("nan"), float(r0[i_min])
>     j = int(peaks[np.argmax(props["prominences"])])
>     return float(Gs[j] - Gs[i_min]), float(r0[j]), float(r0[i_min])
> 
> 
> '''
> s=s[:old_start]+new_barrier+s[old_end:]
> s=s.replace('''        b, rts, _ = barrier(r0, g); bar.append(b); pos.append(rts)''','''        b, rts, _ = barrier(r0, g); bar.append(b); pos.append(rts)
>     found = float(np.mean(np.array(bar) > 0))''')
> s=s.replace('''                barrier_mean=float(np.mean(bar)), barrier_sd=float(np.std(bar)),''','''                barrier_mean=float(np.mean(bar)), barrier_sd=float(np.std(bar)), barrier_found=found,
>                 barrier_mean_found=float(np.mean([b for b in bar if b > 0])) if found > 0 else 0.0,''')
> s=s.replace('''    print(f"barrier (max minus bound minimum): {res['barrier_mean']:.2f} +/- {res['barrier_sd']:.2f} kcal/mol")
>     print(f"barrier position r0: {res['ts_pos_mean']:.2f} +/- {res['ts_pos_sd']:.2f} A")''','''    print(f"a barrier peak was found in {100*res['barrier_found']:.0f}% of the bootstrap profiles")
>     if res['barrier_found'] > 0:
>         print(f"barrier height where found: {res['barrier_mean_found']:.2f} kcal/mol (all samples, zeros included: {res['barrier_mean']:.2f} +/- {res['barrier_sd']:.2f})")
>         print(f"barrier position r0: {res['ts_pos_mean']:.2f} +/- {res['ts_pos_sd']:.2f} A")
>     else:
>         print("no barrier: the profile has no interior peak between the unbound end and the bound minimum")''')
> s=s.replace('''ax.set_title(f"{label} ({N} runs; barrier {res['barrier_mean']:.2f} +/- {res['barrier_sd']:.2f})", fontsize=9)''','')
> s=s.replace('''ax.set_title(f"{a.label} ({N} runs; barrier {res['barrier_mean']:.2f} +/- {res['barrier_sd']:.2f})", fontsize=9)''','''ax.set_title(f"{a.label} ({N} runs; barrier found in {100*res['barrier_found']:.0f}% of bootstraps)", fontsize=9)''')
> open("smd/jarzynski.py","w").write(s)
> import py_compile; py_compile.compile("smd/jarzynski.py",doraise=True); print("compiles")

### Output 58

> compiles

### Code 59

> import sys, importlib, numpy as np
> sys.path.insert(0,"smd"); import jarzynski as J; importlib.reload(J)
> kT=J.KB*300; r0=np.linspace(7.0,2.5,451); rng=np.random.default_rng(3)
> def run(G_true,N,sig=0.3,label=""):
>     prog=(7.0-r0)/4.5; z=rng.normal(size=(N,1))
>     W=G_true[None,:]+sig*z*prog[None,:]+rng.normal(0,0.02,size=(N,len(r0))).cumsum(1)*0.2
>     res=J.analyse(r0,W-W[:,[0]],-np.ones_like(W),nboot=300)
>     print(f"{label}: found in {100*res['barrier_found']:.0f}% of bootstraps | height where found {res['barrier_mean_found']:.2f} | position {res['ts_pos_mean']:.2f} A")
> hump=0.8*np.exp(-((r0-4.2)/0.4)**2)-1.5*np.exp(-((r0-3.2)/0.5)**2)
> slope=-2.6*(7.0-r0)/4.5
> flat_well=-1.5*np.exp(-((r0-3.2)/0.5)**2)
> run(hump-hump[0],20,label="hump (true barrier 0.8 above the unbound side, minimum -1.5)")
> run(slope,20,label="plain downhill slope                                          ")
> run(flat_well,20,label="well with no hump                                             ")
> # fake pull data from the dry run
> import glob
> r,W,w=J.load(sorted(glob.glob("dry/pull_*/work.dat.csv"))); res=J.analyse(r,W,w,nboot=300)
> print("fake pull data: barrier found in %.0f%% of bootstraps"%(100*res['barrier_found']))

### Output 59

> hump (true barrier 0.8 above the unbound side, minimum -1.5): found in 100% of bootstraps | height where found 2.28 | position 4.22 A
> plain downhill slope                                          : found in 0% of bootstraps | height where found 0.00 | position nan A
> well with no hump                                             : found in 2% of bootstraps | height where found 1.43 | position 4.42 A
> fake pull data: barrier found in 14% of bootstraps
> 
> ./smd/jarzynski.py:81: RuntimeWarning: Mean of empty slice
>   ts_pos_mean=float(np.nanmean(pos)), ts_pos_sd=float(np.nanstd(pos)),
> ~/.claude-science/conda/envs/python/lib/python3.11/site-packages/numpy/lib/_nanfunctions_impl.py:1997: RuntimeWarning: Degrees of freedom <= 0 for slice.
>   var = nanvar(a, axis=axis, dtype=dtype, out=out, ddof=ddof,

### Code 60

> s=open("smd/jarzynski.py").read()
> s=s.replace("ts_pos_mean=float(np.nanmean(pos)), ts_pos_sd=float(np.nanstd(pos)),",
>             "ts_pos_mean=float(np.nanmean(pos)) if np.any(~np.isnan(pos)) else float('nan'), ts_pos_sd=float(np.nanstd(pos)) if np.any(~np.isnan(pos)) else float('nan'),")
> open("smd/jarzynski.py","w").write(s)
> import py_compile, warnings, importlib, sys, glob, numpy as np
> py_compile.compile("smd/jarzynski.py",doraise=True)
> sys.path.insert(0,"smd"); import jarzynski as J; importlib.reload(J)
> with warnings.catch_warnings():
>     warnings.simplefilter("error")
>     r,W,w=J.load(sorted(glob.glob("dry/pull_*/work.dat.csv"))); J.analyse(r,W,w,nboot=50)
> print("no warnings")

### Output 60

> no warnings

### Code 61

> check = r'''"""Find out what sander's "work" column means, from a very short pull written with DUMPFREQ istep1=1 (one row per step).
> 
>     python check_work.py work_test/work.dat [rk2]        (rk2 = the value in dist.RST, default 5000)
> 
> Columns of work.dat: target distance, actual distance, force, work. We test two things:
>   1. does the work increment equal  force * (change of target distance)?          (c1 should be +1 or -1)
>   2. does it equal  -2*rk2*(actual-target)*(change of target), i.e. restraint energy rk2*(r-target)^2 ?  (c2 = 1)
>      c2 = 0.5 would mean the energy is 0.5*rk2*(r-target)^2, so rk2 equals the usual spring constant.
> It also tests whether column 4 is cumulative (increments of col 4 fit) or per-step (col 4 itself fits).
> """
> import sys, numpy as np
> 
> def parse(path):
>     rows = []
>     for line in open(path):
>         t = line.split()
>         if len(t) < 4: continue
>         try: rows.append([float(x) for x in t[:4]])
>         except ValueError: continue
>     return np.array(rows)
> 
> def fit(x, y):
>     c = float(x @ y) / float(x @ x)
>     res = y - c * x
>     r2 = 1 - float(res @ res) / float((y - y.mean()) @ (y - y.mean()))
>     return c, r2
> 
> def main():
>     path = sys.argv[1]; rk2 = float(sys.argv[2]) if len(sys.argv) > 2 else 5000.0
>     a = parse(path)
>     if len(a) < 20: sys.exit(f"only {len(a)} rows; run the work test with istep1=1")
>     t, r, F, W = a.T
>     dt = np.diff(t); dW = np.diff(W)
>     x1 = F[1:] * dt
>     x2 = -2 * rk2 * (r[1:] - t[1:]) * dt
>     print(f"{len(a)} rows; target {t[0]:.4f} -> {t[-1]:.4f} A; work first {W[0]:.4f}, last {W[-1]:.4f}")
>     for name, y in (("increments of column 4 (cumulative work)", dW), ("column 4 itself (per-step work)", W[1:])):
>         c1, r21 = fit(x1, y); c2, r22 = fit(x2, y)
>         print(f"{name}:  force*d(target): c1={c1:+.3f} R2={r21:.3f}  |  -2*rk2*(r-t)*d(target): c2={c2:+.3f} R2={r22:.3f}")
>     print("Read it: the line with R2 close to 1 is the right interpretation of column 4; its c is the scale (see the docstring).")
>     print("If no R2 is near 1, the column is not what we assume (or the file has too few printed digits): stop and read the manual.")
> 
> if __name__ == "__main__":
>     main()
> '''
> open("amber_smd/check_work.py","w").write(check)
> runner = r'''#!/bin/bash
> # 400-step test pull that prints one row per step, to find out what sander's work column means.   bash run_work_test.sh 1
> # Takes a minute. The target only moves 7.0 -> 6.6 A, so it is gentle. Needs the same files as run_pull.sh.
> set -e
> SANDER=${SANDER:-sander}
> ID=$(printf %02d $1)
> P=system.prmtop; PDB=system_solvated.pdb; START=prod_$ID.rst7
> NIT=$(awk '/^ATOM|^HETATM/ && substr($0,18,3)=="CCN" && substr($0,13,4)~/N1/ {print substr($0,7,5)+0; exit}' $PDB)
> AMM=$(awk '/^ATOM|^HETATM/ && substr($0,18,3)=="NH3" && substr($0,13,4)~/N1/ {print substr($0,7,5)+0; exit}' $PDB)
> mkdir -p work_test
> cat > work_test/dist.RST <<EOF
> &rst
>   iat=$NIT,$AMM,
>   r1=0.0, r2=7.0, r3=7.0, r4=50.0,
>   r1a=0.0, r2a=6.6, r3a=6.6, r4a=50.0,
>   rk2=5000.0, rk3=5000.0,
>   nstep1=0, nstep2=400,
> /
> EOF
> sed -e 's/nstlim=1000000/nstlim=400/' -e 's/istep1=1000/istep1=1/' -e 's/ntwr=1000000/ntwr=400/' -e 's/ntpr=10000/ntpr=100/' pull.in > work_test/pull.in
> cd work_test
> $SANDER -O -i pull.in -o pull.out -p ../$P -c ../$START -r pull.rst7 -ref ../$START
> python3 ../check_work.py work.dat 5000
> '''
> open("amber_smd/run_work_test.sh","w").write(runner)
> print("written")

### Output 61

> written

### Code 62

> bash -n amber_smd/run_work_test.sh && echo "syntax ok"
> cd dry && cp ../amber_smd/check_work.py ../amber_smd/run_work_test.sh . 
> python3 - <<'PY'
> import numpy as np
> rng=np.random.default_rng(0); n=400; rk2=5000.0
> t=np.linspace(7.0,6.6,n+1)[1:]; r=t+0.02+rng.normal(0,0.008,n)
> def write(name,energy_half,cum=True,sign=1):
>     # E = rk2*d^2 (energy_half False) or 0.5*rk2*d^2 (True); force F=-dE/dr; dW = dE/dtarget * dtarget
>     d=r-t; k=rk2*(0.5 if energy_half else 1.0)*2   # dE/dr = 2*k_eff*d with k_eff=rk2*(0.5 or 1)
>     F=-(rk2*(1.0 if energy_half else 2.0))*d
>     dtarget=np.diff(np.concatenate([[7.0],t]))
>     dW=sign*F*dtarget
>     W=np.cumsum(dW) if cum else dW
>     with open(name,"w") as f:
>         for a,b,c,e in zip(t,r,F,W): f.write(f"{a:12.6f}{b:12.6f}{c:12.6f}{e:12.6f}\n")
> write("wA.dat",False)            # E = rk2*d^2, cumulative
> write("wB.dat",True)             # E = 0.5*rk2*d^2, cumulative
> write("wC.dat",False,cum=False)  # per-step work
> write("wD.dat",False,sign=-1)    # opposite sign
> PY
> for f in wA wB wC wD; do echo "=== $f"; python3 check_work.py $f.dat 5000 | tail -4 | head -3; done

### Output 62

> syntax ok
> === wA
> increments of column 4 (cumulative work):  force*d(target): c1=+1.000 R2=1.000  |  -2*rk2*(r-t)*d(target): c2=+1.000 R2=1.000
> column 4 itself (per-step work):  force*d(target): c1=+172.862 R2=-0.508  |  -2*rk2*(r-t)*d(target): c2=+172.862 R2=-0.508
> Read it: the line with R2 close to 1 is the right interpretation of column 4; its c is the scale (see the docstring).
> === wB
> increments of column 4 (cumulative work):  force*d(target): c1=+1.000 R2=1.000  |  -2*rk2*(r-t)*d(target): c2=+0.500 R2=1.000
> column 4 itself (per-step work):  force*d(target): c1=+172.862 R2=-0.508  |  -2*rk2*(r-t)*d(target): c2=+86.431 R2=-0.508
> Read it: the line with R2 close to 1 is the right interpretation of column 4; its c is the scale (see the docstring).
> === wC
> increments of column 4 (cumulative work):  force*d(target): c1=+0.141 R2=0.071  |  -2*rk2*(r-t)*d(target): c2=+0.141 R2=0.071
> column 4 itself (per-step work):  force*d(target): c1=+1.000 R2=1.000  |  -2*rk2*(r-t)*d(target): c2=+1.000 R2=1.000
> Read it: the line with R2 close to 1 is the right interpretation of column 4; its c is the scale (see the docstring).
> === wD
> increments of column 4 (cumulative work):  force*d(target): c1=-1.000 R2=1.000  |  -2*rk2*(r-t)*d(target): c2=-1.000 R2=1.000
> column 4 itself (per-step work):  force*d(target): c1=-172.862 R2=-0.508  |  -2*rk2*(r-t)*d(target): c2=-172.862 R2=-0.508
> Read it: the line with R2 close to 1 is the right interpretation of column 4; its c is the scale (see the docstring).

### Code 63

> cd amber_smd
> python3 - <<'PY'
> s=open("run_equil.sh").read()
> s=s.replace('prev=heat2.rst7\n','''if [ "$STOP_AFTER" = "heat2" ]; then echo "stopped after heating: heat2.rst7 is ready"; exit 0; fi
> prev=heat2.rst7
> ''')
> s=s.replace("#   SANDER=\"mpirun -np 8 sander.MPI\" bash run_equil.sh","#   SANDER=\"mpirun -np 8 sander.MPI\" bash run_equil.sh\n#   STOP_AFTER=heat2 bash run_equil.sh      (only minimise + heat, about 45 ps; enough for run_work_test.sh)")
> open("run_equil.sh","w").write(s)
> t=open("run_work_test.sh").read()
> t=t.replace("#   bash run_work_test.sh 1","#   bash run_work_test.sh heat2.rst7        (or a snapshot number, e.g. 1, to use prod_01.rst7)")
> t=t.replace('ID=$(printf %02d $1)\nP=system.prmtop; PDB=system_solvated.pdb; START=prod_$ID.rst7',
> '''if [ -f "$1" ]; then START=$1; else START=prod_$(printf %02d $1).rst7; fi
> [ -f "$START" ] || { echo "missing start file $START"; exit 1; }
> P=system.prmtop; PDB=system_solvated.pdb''')
> open("run_work_test.sh","w").write(t)
> PY
> bash -n run_equil.sh && bash -n run_work_test.sh && echo "syntax ok"
> # dry run with the fake sander
> rm -rf ../dry2 && mkdir ../dry2 && cp * ../dry2/ && cp ../dry/fake_sander ../dry/system_solvated.pdb ../dry2/ && cd ../dry2
> touch system.prmtop system.inpcrd
> SANDER=$(pwd)/fake_sander STOP_AFTER=heat2 bash run_equil.sh | tail -1
> ls *.rst7
> # fake sander writes a pull-style work.dat; for the work test it must write per-step rows, so adapt the stub
> cat > fake2 <<'EOF'
> #!/bin/bash
> while [ $# -gt 0 ]; do case $1 in -o) O=$2; shift;; -r) R=$2; shift;; esac; shift; done
> touch "$O" "$R"
> python3 - <<'PY'
> import numpy as np
> rng=np.random.default_rng(0); n=400; rk2=5000.0
> t=np.linspace(7.0,6.6,n+1)[1:]; r=t+0.02+rng.normal(0,0.008,n); F=-2*rk2*(r-t); dW=F*np.diff(np.concatenate([[7.0],t])); W=np.cumsum(dW)
> open("work.dat","w").write("".join(f"{a:12.6f}{b:12.6f}{c:12.6f}{d:12.6f}\n" for a,b,c,d in zip(t,r,F,W)))
> PY
> EOF
> chmod +x fake2
> SANDER=$(pwd)/fake2 bash run_work_test.sh heat2.rst7 | tail -4 | cut -c1-150
> echo "--- with a snapshot number but no snapshot file:"; SANDER=$(pwd)/fake2 bash run_work_test.sh 1 2>&1 | tail -1

### Output 63

> Command is too complex to screen for env-var injection; simplify it.

### Code 64

> import os, subprocess, shutil
> os.chdir(os.path.expanduser(os.getcwd()))
> s=open("amber_smd/run_equil.sh").read()
> if "STOP_AFTER" not in s:
>     s=s.replace('prev=heat2.rst7\n','if [ "$STOP_AFTER" = "heat2" ]; then echo "stopped after heating: heat2.rst7 is ready"; exit 0; fi\nprev=heat2.rst7\n')
>     s=s.replace('#   SANDER="mpirun -np 8 sander.MPI" bash run_equil.sh','#   SANDER="mpirun -np 8 sander.MPI" bash run_equil.sh\n#   STOP_AFTER=heat2 bash run_equil.sh      (only minimise + heat, about 45 ps; enough for run_work_test.sh)')
>     open("amber_smd/run_equil.sh","w").write(s)
> t=open("amber_smd/run_work_test.sh").read()
> if 'if [ -f "$1" ]' not in t:
>     t=t.replace("#   bash run_work_test.sh 1","#   bash run_work_test.sh heat2.rst7     (or a snapshot number, e.g. 1, to use prod_01.rst7)")
>     t=t.replace('ID=$(printf %02d $1)\nP=system.prmtop; PDB=system_solvated.pdb; START=prod_$ID.rst7',
>       'if [ -f "$1" ]; then START=$1; else START=prod_$(printf %02d $1).rst7; fi\n[ -f "$START" ] || { echo "missing start file $START"; exit 1; }\nP=system.prmtop; PDB=system_solvated.pdb')
>     open("amber_smd/run_work_test.sh","w").write(t)
> for f in ("run_equil.sh","run_work_test.sh"):
>     print(f, subprocess.run(["bash","-n",f"amber_smd/{f}"],capture_output=True,text=True).returncode==0)
> print("STOP_AFTER" in open("amber_smd/run_equil.sh").read(), 'if [ -f "$1" ]' in open("amber_smd/run_work_test.sh").read())

### Output 64

> run_equil.sh True
> run_work_test.sh True
> True True

### Code 65

> import os, subprocess, shutil, glob
> shutil.rmtree("dry2",ignore_errors=True); os.makedirs("dry2")
> for f in glob.glob("amber_smd/*"):
>     if os.path.isfile(f): shutil.copy(f,"dry2")
> shutil.copy("dry/system_solvated.pdb","dry2") if os.path.exists("dry/system_solvated.pdb") else shutil.copy("dry/system_R10_100.pdb","dry2/system_solvated.pdb")
> open("dry2/system.prmtop","w").close(); open("dry2/system.inpcrd","w").close()
> fake=r'''#!/bin/bash
> while [ $# -gt 0 ]; do case $1 in -o) O=$2; shift;; -r) R=$2; shift;; esac; shift; done
> touch "$O" "$R"
> python3 - <<'PY'
> import numpy as np
> rng=np.random.default_rng(0); n=400; rk2=5000.0
> t=np.linspace(7.0,6.6,n+1)[1:]; r=t+0.02+rng.normal(0,0.008,n); F=-2*rk2*(r-t); dW=F*np.diff(np.concatenate([[7.0],t])); W=np.cumsum(dW)
> open("work.dat","w").write("".join(f"{a:12.6f}{b:12.6f}{c:12.6f}{d:12.6f}\n" for a,b,c,d in zip(t,r,F,W)))
> PY
> '''
> open("dry2/fake","w").write(fake); os.chmod("dry2/fake",0o755)
> env={**os.environ,"SANDER":os.path.abspath("dry2/fake"),"STOP_AFTER":"heat2"}
> r=subprocess.run(["bash","run_equil.sh"],cwd="dry2",env=env,capture_output=True,text=True); print(r.stdout.strip().splitlines()[-1], r.returncode)
> print(sorted(glob.glob("dry2/*.rst7")))
> env2={**os.environ,"SANDER":os.path.abspath("dry2/fake")}
> r=subprocess.run(["bash","run_work_test.sh","heat2.rst7"],cwd="dry2",env=env2,capture_output=True,text=True)
> print(r.returncode); print("\n".join(l[:140] for l in r.stdout.splitlines()[:3])); print(r.stderr[-300:])
> r=subprocess.run(["bash","run_work_test.sh","1"],cwd="dry2",env=env2,capture_output=True,text=True); print("no such snapshot ->",r.stdout.strip(),r.returncode)

### Output 65

> stopped after heating: heat2.rst7 is ready 0
> ['dry2/heat1.rst7', 'dry2/heat2.rst7', 'dry2/min.rst7']
> 0
> 400 rows; target 6.9990 -> 6.6000 A; work first 0.2101, last 78.8282
> increments of column 4 (cumulative work):  force*d(target): c1=+1.000 R2=1.000  |  -2*rk2*(r-t)*d(target): c2=+1.000 R2=1.000
> column 4 itself (per-step work):  force*d(target): c1=+172.862 R2=-0.508  |  -2*rk2*(r-t)*d(target): c2=+172.862 R2=-0.508
> 
> no such snapshot -> missing start file prod_01.rst7 1

### Code 66

> c = host.compute.create('phoenix')
> r = c.call_command("hostname; whoami; pwd", intent="Check that phoenix is reachable (read-only: hostname, user, current folder)")
> print(r.exit_code); print(r.stdout[-500:]); print(r.stderr[-300:])

### Output 66

> 255
> 
> Connection closed by UNKNOWN port 65535

### Code 67

> import os, shutil, tarfile
> ids={
>  "cap_builder.py":"e97376d5-0d1d-49d8-b896-9faf4e28a6ea","place_molecules.py":"92e5b02d-fabf-4818-b6ca-53474fafc231",
>  "build_system.sh":"862c150a-7f29-479c-9f5f-0112fc518987","system_R10_100.pdb":"62d73db6-6fec-4dba-a3c1-420c2da2e360",
>  "min.in":"b81dbb53-bdf1-4139-98ff-babb119cfc55","heat1.in":"d0621638-0b4b-44f8-b77b-5cfa691de806",
>  "heat2.in":"316b7d59-f90d-406f-b2b5-5338c3a19c05","prod.in":"9460f27f-b127-4362-848f-ff59b64b3fd4",
>  "pull.in":"bd3d6893-04be-4c04-a5c6-4b8c2a674d51","run_equil.sh":"3ec486f6-fa8e-4c23-962a-8da772c252d3",
>  "run_work_test.sh":"efa479a5-56e9-4fda-8f0b-256e46cee81a","check_work.py":"43dbada4-001e-411c-8719-6bee13c1b9fa",
>  "run_pull.sh":"d878ed0d-8418-450a-9d0a-7d0560399159","qsub_pull.sh":"4e09b00b-9c22-41a2-91e1-6f1e5ef820a3",
>  "dump2csv.py":"3449ef54-6c87-4365-bcae-f1ad4025481a","jarzynski.py":"c4902df1-3ff7-4498-8680-99747e5488eb",
>  "check_cap.py":"b274bc52-08d6-4e63-af1c-bc10d8b9b851"}
> os.makedirs("bundle/hackathon_smd",exist_ok=True)
> for name,v in ids.items():
>     shutil.copy(host.artifact_path(v),f"bundle/hackathon_smd/{name}")
> with tarfile.open("hackathon_smd_bundle.tar.gz","w:gz") as t: t.add("bundle/hackathon_smd",arcname="hackathon_smd")
> with tarfile.open("hackathon_smd_bundle.tar.gz") as t: names=sorted(m.name.split("/")[-1] for m in t.getmembers() if m.isfile())
> print(len(names), names)
> # the bundle must hold the latest versions: confirm the five files that were re-saved
> for n in ("run_equil.sh","run_work_test.sh","jarzynski.py"):
>     print(n, "STOP_AFTER" in open(f"bundle/hackathon_smd/{n}").read() if n=="run_equil.sh" else ('if [ -f "$1" ]' in open(f"bundle/hackathon_smd/{n}").read() if n=="run_work_test.sh" else "find_peaks" in open(f"bundle/hackathon_smd/{n}").read()))

### Output 67

> 17 ['build_system.sh', 'cap_builder.py', 'check_cap.py', 'check_work.py', 'dump2csv.py', 'heat1.in', 'heat2.in', 'jarzynski.py', 'min.in', 'place_molecules.py', 'prod.in', 'pull.in', 'qsub_pull.sh', 'run_equil.sh', 'run_pull.sh', 'run_work_test.sh', 'system_R10_100.pdb']
> run_equil.sh True
> run_work_test.sh True
> jarzynski.py True

### Code 68

> c = host.compute.create('felicia')
> r = c.call_command("true", intent="Connect to felicia (trivial command) so you can enter the SSH password")
> print(r.exit_code, r.ok); print(r.stdout[-300:]); print(r.stderr[-300:])

### Output 68

> ProviderError: host.compute.ssh: ssh exec failed: SSH password rejected by 'felicia'. The password you entered was refused by the host, so it was discarded (it is never saved). Check it, then ask the agent to connect to this host from a conversation to be prompted again.
>   next: This SSH host needs a password the user has not provided (or the one they typed was rejected). Do NOT retry on your own — call ask_about_compute to surface it, and retry only once they confirm.

### Code 69

> c = host.compute.create('felicia')
> r = c.call_command("hostname; whoami; ls -ld /alexandria1/xexterns/gioakeimidis/hackathon", intent="Connect to felicia and check the hackathon folder exists (read-only)")
> print(r.exit_code, r.ok); print(r.stdout[-600:]); print(r.stderr[-300:])

### Output 69

> 0 True
> felicia
> gioakeimidis
> drwxrwxr-x 1 gioakeimidis gioakeimidis 190 nov 20 16:47 /alexandria1/xexterns/gioakeimidis/hackathon

### Code 70

> r = c.call_command("ls -la /alexandria1/xexterns/gioakeimidis/hackathon; echo ---; ls -d /alexandria1/xexterns/gioakeimidis/hackathon/smd 2>&1; echo ---; df -h /alexandria1/xexterns/gioakeimidis/hackathon | tail -1; which tleap sander antechamber python3 2>&1",
>                    intent="List the hackathon folder and check free space and tools (read-only)")
> print(r.stdout[-1500:])
> print([m for m in dir(c) if not m.startswith('_')])

### Output 70

> total 28
> drwxrwxr-x 1 gioakeimidis gioakeimidis  190 nov 20 16:47 .
> drwxr-xr-x 1 gioakeimidis root          416 nov 18 20:45 ..
> -rw-r--r-- 1 gioakeimidis ggutierrez   2878 nov 13 14:28 cap_builder.py
> -rw-r--r-- 1 gioakeimidis ggutierrez    951 nov 13 14:28 check_cap.py
> -rw-r--r-- 1 gioakeimidis ggutierrez   4543 nov 13 14:43 place_molecules.py
> drwxr-xr-x 1 gioakeimidis ggutierrez    108 nov 16 11:12 __pycache__
> -rw-r--r-- 1 gioakeimidis ggutierrez   2216 nov 17 11:29 r10_s0_o0.pdb
> -rw-r--r-- 1 gioakeimidis ggutierrez    328 nov 16 15:03 run_cap.py
> -rw-r--r-- 1 gioakeimidis ggutierrez   2216 nov 16 15:02 try.pdb
> drwxr-xr-x 1 gioakeimidis ggutierrez      0 nov 20 16:47 validation
> ---
> ls: cannot access '/alexandria1/xexterns/gioakeimidis/hackathon/smd': No such file or directory
> ---
> 161.116.92.221:/volume1/alexandria1  123T   97T   27T  79% /alexandria1
> /usr/bin/python3
> 
> ['attach_job', 'call_command', 'close', 'concurrency', 'download', 'family', 'name', 'notes', 'provider_params', 'run_command', 'sandbox_expires_at', 'sandbox_id', 'submit_job', 'upload']

### Code 71

> help(c.upload)
> import hashlib
> ids={"cap_builder.py":"e97376d5-0d1d-49d8-b896-9faf4e28a6ea","check_cap.py":"b274bc52-08d6-4e63-af1c-bc10d8b9b851","place_molecules.py":"92e5b02d-fabf-4818-b6ca-53474fafc231"}
> for n,v in ids.items():
>     loc=hashlib.sha256(open(host.artifact_path(v),"rb").read()).hexdigest()
>     rem=c.call_command(f"sha256sum /alexandria1/xexterns/gioakeimidis/hackathon/{n} | cut -d' ' -f1",intent=f"Checksum of existing {n} on felicia (read-only)").stdout.strip()
>     print(n,"identical" if loc==rem else f"DIFFERENT local {loc[:12]} remote {rem[:12]}")

### Output 71

> Help on method upload in module __main__:
> 
> upload(local, remote, *, intent=None) method of __main__._OperonComputeInstance instance
>     WHAT copy one workspace file to the host's scratch tree
>     [ssh only]; 256MB cap, path-jailed at both ends. For job inputs
>     DON'T upload — c.submit_job(inputs=['file'] or [{'src': 'file',
>     'dst': ...}]) stages for you; this is for one-off
>     placement (config you're not submitting, seeding a shared dir).
>     RETURNS the host transfer dict. RAISES TransferTooLarge,
>     ApprovalDenied, NotSupported (byoc). NEXT reference the remote
>     path in a later command; ``intent`` is the optional card
>     headline.
> 
> cap_builder.py identical
> check_cap.py identical
> place_molecules.py identical

### Code 72

> import os, hashlib
> dest="/alexandria1/xexterns/gioakeimidis/hackathon/smd"
> r=c.call_command(f"test -e {dest} && echo EXISTS || mkdir {dest} && echo created", intent="Create a NEW folder smd inside the hackathon folder (fails safely if it exists)")
> print(r.stdout.strip(), r.stderr.strip()[-200:])
> names=["build_system.sh","system_R10_100.pdb","min.in","heat1.in","heat2.in","prod.in","pull.in","run_equil.sh","run_work_test.sh","check_work.py","run_pull.sh","qsub_pull.sh","dump2csv.py","jarzynski.py"]
> print([n for n in names if not os.path.exists(f"bundle/hackathon_smd/{n}")] or "all local files present")
> ok=[];bad=[]
> if r.stdout.strip().endswith("created"):
>     for n in names:
>         try:
>             c.upload(f"bundle/hackathon_smd/{n}", f"{dest}/{n}", intent=f"Copy {n} into the new smd folder on felicia")
>             ok.append(n)
>         except Exception as e:
>             bad.append((n,str(e)[:160])); break
> print("uploaded:",len(ok),"| problems:",bad)

### Output 72

> created 
> all local files present
> uploaded: 0 | problems: [('build_system.sh', "host.compute.scp: remote path must be under scratch_root '~/.claude-science-scratch'.")]

### Code 73

> import hashlib
> stage="/home/gioakeimidis/.claude-science-scratch/smd_stage"
> c.call_command(f"mkdir -p {stage}", intent="Create a temporary staging folder in felicia's scratch area")
> bad=[]
> for n in names:
>     try: c.upload(f"bundle/hackathon_smd/{n}", f"{stage}/{n}", intent=f"Stage {n} in scratch")
>     except Exception as e: bad.append((n,str(e)[:140])); break
> print("staged problems:",bad)
> if not bad:
>     r=c.call_command(f"cp -n {stage}/* {dest}/ && ls -l {dest}", intent="Copy the staged files into the new smd folder (cp -n: never overwrites)")
>     print(r.stdout[-1800:], r.stderr[-200:])
>     lines=c.call_command(f"cd {dest} && sha256sum *", intent="Checksum the copied files on felicia (read-only)").stdout.split("\n")
>     rem={l.split()[1]:l.split()[0] for l in lines if l.strip()}
>     res={n:(hashlib.sha256(open(f"bundle/hackathon_smd/{n}","rb").read()).hexdigest()==rem.get(n)) for n in names}
>     print("verified identical:",sum(res.values()),"of",len(names),"| mismatches:",[n for n,v in res.items() if not v])
>     if all(res.values()):
>         c.call_command(f"rm -r {stage}", intent="Remove the temporary staging folder I created in scratch")
>         print("staging folder removed")

### Output 73

> staged problems: []
> total 60
> -rw-r--r-- 1 gioakeimidis gioakeimidis 2388 nov 20 16:53 build_system.sh
> -rw-r--r-- 1 gioakeimidis gioakeimidis 2175 nov 20 16:53 check_work.py
> -rw-r--r-- 1 gioakeimidis gioakeimidis 1214 nov 20 16:53 dump2csv.py
> -rw-r--r-- 1 gioakeimidis gioakeimidis  414 nov 20 16:53 heat1.in
> -rw-r--r-- 1 gioakeimidis gioakeimidis  431 nov 20 16:53 heat2.in
> -rw-r--r-- 1 gioakeimidis gioakeimidis 5771 nov 20 16:53 jarzynski.py
> -rw-r--r-- 1 gioakeimidis gioakeimidis  221 nov 20 16:53 min.in
> -rw-r--r-- 1 gioakeimidis gioakeimidis  359 nov 20 16:53 prod.in
> -rw-r--r-- 1 gioakeimidis gioakeimidis  457 nov 20 16:53 pull.in
> -rw-r--r-- 1 gioakeimidis gioakeimidis  290 nov 20 16:53 qsub_pull.sh
> -rw-r--r-- 1 gioakeimidis gioakeimidis 1155 nov 20 16:53 run_equil.sh
> -rw-r--r-- 1 gioakeimidis gioakeimidis 1243 nov 20 16:53 run_pull.sh
> -rw-r--r-- 1 gioakeimidis gioakeimidis 1175 nov 20 16:53 run_work_test.sh
> -rw-r--r-- 1 gioakeimidis gioakeimidis 2216 nov 20 16:53 system_R10_100.pdb
>  
> verified identical: 14 of 14 | mismatches: []
> staging folder removed

### Code 74

> cmd = r'''echo "== cores/mem"; nproc; free -h | sed -n 2p
> echo "== gpu"; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader 2>&1 | head -3
> echo "== amber on PATH"; which tleap antechamber sqm sander sander.MPI pmemd 2>&1 | head
> echo "== AMBERHOME=$AMBERHOME"
> echo "== modules"; (module avail 2>&1 | grep -i -E "amber|cuda" | head -5) || true
> echo "== conda envs"; (ls -d ~/miniconda3/envs/* ~/anaconda3/envs/* ~/.conda/envs/* /opt/*conda*/envs/* 2>/dev/null | head -10) || true
> echo "== amber dirs"; (ls -d /opt/amber* /usr/local/amber* ~/amber* /alexandria1/*/amber* 2>/dev/null | head -5) || true
> echo "== python"; python3 -c "import numpy, scipy, matplotlib; print('numpy/scipy/matplotlib ok')" 2>&1 | tail -1
> echo "== scheduler"; which qsub sbatch 2>&1 | head -2'''
> r=c.call_command(cmd, intent="Check felicia's cores, GPU, Amber tools and Python packages (read-only)", login_shell=True)
> print(r.stdout[-2500:]); print(r.stderr[-300:])

### Output 74

> ApprovalDenied: host.compute.ssh: User declined: Check felicias cores, GPU, Amber tools and Python packages (read-only)

### Code 75

> c = host.compute.create('felicia')
> rep = c.close(intent="Disconnect from felicia as requested; nothing further will run there")
> print(rep)

### Output 75

> CloseReport(
>   terminated=[],
>   cancelled_jobs=[],
>   removed_workdirs=0,
>   preserved_workdirs=[],
>   kept_for_slurm=[],
>   deferred_harvesting=[],
>   deferred_recoverable=[],
>   kept_in_use=[],
>   terminate_queued=[],
>   already_closed=True)

### Code 76

> md = r'''# CLAUDE.md: hackathon project handoff (ML potentials in steered MD)
> 
> Written at the end of a long session in Claude Science. Read this first. Facts marked VERIFIED were checked against the paper's SI or by running code. Facts marked UNTESTED or UNKNOWN were not.
> 
> ## Goal
> Reproduce, with a classical force field, the water-shielded hydrogen-bond effect of Schmidtke et al., JACS 2011, 133, 18903 (SI file ja207494u_si_001.pdf). Then test whether pretrained ML interatomic potentials (ML/MM in OpenMM via openmm-ml; ANI-2x, MACE-OFF, optionally AIMNet2) change the barrier. Scope for the hackathon: hydrogen bonds only, in the paper's toy model. Halogen bonds and pi-stacking are future work (swap the molecule at the bottom of the cup and the probe).
> Do NOT present anything as a result until it has been run. The pitch text uses "will" for all unrun work.
> 
> ## The model (paper's artificial binding site)
> - Acetonitrile (acceptor N) at the bottom of a cup of one-site methane spheres, ammonia probe pulled in through TIP3P water. The cup opens towards the probe. Probe starts 7.0 A from the nitrile N.
> - Paper's printed caps (SI Boxes S1-S3, pp. 14-15) VERIFIED: R5_100 has 15 methanes, R7_100 has 17, R10_100 has 18; nearest-neighbour spacing 2.97-3.05 A. Methane is listed as a single atom (C1). Whether the authors' methane really had no hydrogens is not confirmed (the SI also mentions RESP charges for methane). Working assumption: united atom.
> - SI targets (VERIFIED p. S23): barrier rarely above 0.7 kcal/mol for the flat 10 A cup, up to 1.5 kcal/mol for the 5 A cup; barrier position about 4.0 A (R10_100), 4.3 A (R7_100), 5.0 A (R5_100). A barrier appears when dA < 0 and 2 < A0 < 10 A^2. Do not confuse "dA = -1.5" (a surface-area parameter in Fig. 1 of the main paper) with a 1.5 kcal/mol energy.
> - Exposed vs buried is set by the nitrile offset (Table S5). R10_080 means the nitrile protrudes 2 A towards the sphere centre (offset=+2.0 in our code). Only R5_100, R7_100, R10_100 have printed coordinates; the other 20 Table S5 variants are unchecked.
> - Planned contrast pair: R5_100 (buried, tight cup) vs R10_080 (exposed, flat cup).
> - Paper's SMD protocol (SI p. S16): minimise (restraint 100 kcal/mol/A^2 on C and N), 20 ps heating 200->250 K NVT, 25 ps to 300 K NPT, 1 ns production (restraint 10), 20 snapshots, then 20 pulls 7.0 -> 2.5 A over 1 ns on the N...N distance, spring 5000 kcal/mol/A^2, Langevin gamma 6, Jarzynski average. Bootstrap in the SI: 500 random half-sets.
> 
> ## Files (all small; the whole set is in hackathon_smd_bundle.tar.gz)
> Cap and system:
> - cap_builder.py (v3): build_cap(r, method, seed, offset, ...) returns (methanes, central, probe, axis). Default method "repulsion" (equal charges on a sphere, our own implementation of the idea on Paul Bourke's sphere-points page; his random-then-nudge C code is available as method "bourke" but gives irregular caps, do not use it). Point counts TUNED_N = {5: 34, 7: 70, 10: 144} give ~3.0 A spacing; the plain area formula overestimates. offset > 0 moves the nitrile N towards the sphere centre (more exposed); offset < 0 buries it.
> - check_cap.py: tests cap_builder over seeds 0-9 at r = 5, 7, 10. VERIFIED to pass. Methane count equals the paper's in 6/10 seeds at r=5, 9/10 at r=7, 5/10 at r=10. Seeds matching the paper: r=5 seeds 2,3,4,5,6,8; r=7 all except 2; r=10 seeds 0,3,4,5,9. Always print the count and pick a matching seed. Rerun check_cap.py if numpy or the code changes.
> - place_molecules.py: writes a PDB (united-atom methane CH4, acetonitrile CCN, ammonia NH3). Example: python3 place_molecules.py --r 10 --seed 0 --offset 0 --out system_R10_100.pdb. Ammonia hydrogens are our assumption (the SI lists only N1). Bond lengths and angles are ideal values, so minimise before MD.
> Amber (the paper's engine family; user has AmberTools26 only: sander, tleap, antechamber, NO pmemd):
> - build_system.sh: antechamber (GAFF types, AM1-BCC charges), one-site methane atom type CM with TraPPE-UA-like LJ values (sigma 3.73 A, eps 148 K as remembered; NOT checked against the source, verify), tleap TIP3P box with 10 A margin. UNTESTED against real AmberTools; only the splitting step was tested.
> - min.in, heat1.in, heat2.in, prod.in (50 ps segment, run 20x = 1 ns), pull.in (jar=1), run_equil.sh (STOP_AFTER=heat2 stops after heating), run_pull.sh (writes dist.RST per pull), qsub_pull.sh (Grid Engine array job 1-20), run_work_test.sh + check_work.py, dump2csv.py, jarzynski.py. Tested only with a fake sander stub and synthetic data. NEVER run through real sander.
> - jarzynski.py: Jarzynski profile with 500-half-set bootstrap, barrier counted only if there is a real interior peak (prominence 0.15 kcal/mol), prints the percentage of bootstraps with a peak and the mean dissipated work. VERIFIED on synthetic data (recovers a known profile; plain slope gives 0% barrier). Barrier position is more reliable than barrier height. If mean dissipation is much above kT (about 0.6 kcal/mol) the estimate is biased.
> OpenMM versions of the SMD (smd_openmm.py, in the same project but not in the bundle): written before the user chose Amber. UNTESTED. Kept for the later ML/MM step.
> 
> ## Differences from the paper (say so in any write-up)
> AM1-BCC/GAFF instead of RESP and hand-assigned vdW types; one-site methane with literature LJ values; AmberTools26 sander instead of Amber 9; minimiser switches to conjugate gradient after 2500 steps (paper: steepest descent only; set ncyc=5000 to match); heating restrains only C and N atoms (the SI wording for heating restrains the cup, nitrile and ammonia); binding site held by a restraint (weight 100) in the pulls, not frozen; 1 fs step in pulls; 8 A cut-off; caps match the paper's three printed caps to ~0.3-0.5 A average (best seeds), not atom for atom. Not yet set up: the ammonium/chloride runs and the 7-temperature series (100 pulls each at 280-340 K).
> 
> ## Open questions (resolve before trusting any profile)
> 1. What does sander's work column in work.dat mean (cumulative or per step, sign, and is the energy rk2*(r-r0)^2 or 0.5*rk2*...)? Run run_work_test.sh heat2.rst7 and read the printed R2 lines; if the paper's 5000 means a 0.5k spring, set rk2=2500. dump2csv.py assumes column 4 is cumulative work starting near 0.
> 2. Methane LJ parameters: verify against the TraPPE source.
> 3. Exact jar/DISANG keywords (nstep1/nstep2, r1a..r4a) for the user's Amber version: compare dist.RST and pull.in with Amber tutorial 26 (ambermd.org/tutorials/advanced/tutorial26).
> 4. Methane hydrogens in the authors' simulation (ask the corresponding authors for their Amber input files; this is the surest way to an exact match).
> 
> ## Compute environment (as reported by the user)
> - Their HPC uses Grid Engine (not Slurm): interactive session qrsh -q iqtc09.q -pe smp 1; batch with qsub and #$ directives. Login/gateway node is "portal03"; do not run long jobs there. Whether iqtc10.q is usable and whether any GPU queue exists is UNKNOWN.
> - Conda env "openmm" on the HPC: OpenMM 8.5.2, openmm-ml, torchani 2.8.4. On portal03 OpenMM shows only Reference and CPU, and torch.cuda.is_available() is False (expected on a login node; GPU nodes unchecked).
> - The user says a GPU exists but its model and access are unknown. No GPU is confirmed.
> - A separate server "felicia" holds /alexandria1/xexterns/<user>/hackathon (with the three cap/place scripts) and a subfolder smd/ with 14 files; tleap/sander/antechamber were not found on its default PATH, cores and GPU unchecked.
> - Timing (all UNMEASURED guesses, about 3x uncertain): serial sander perhaps 1-4 ns/day for the ~3,000-5,000-atom box; one 1 ns pull perhaps 12-48 h on one core; 20 pulls of one system 240-960 core-hours. Measure first: wall time at the end of work_test/pull.out times 2500 = one full pull. If time is short use 200 ps pulls and ~10 repeats per system, and compare ML and force-field runs only at the same pulling speed.
> 
> ## ML/MM plan (later, only after the force-field baseline shows the pattern: barrier when buried, none when exposed)
> - ML region: acetonitrile, ammonia and about 6-10 nearby waters (number undecided). The methane cup and bulk water stay on the force field (the one-site methane is not a molecule the ML models know; explicit CH4 hydrogens clash at 3 A spacing). Waters crossing the ML/MM boundary are the main artefact risk; optional all-ML control: acetonitrile, NH3 and about 30-50 waters, no cup.
> - Models: MACE-OFF small (main), ANI-2x (baseline, least accurate in recent benchmarks), AIMNet2 optional; UMA/OrbMol only for re-scoring saved snapshots (needs a GPU). All ML-region atoms are neutral C/H/N/O, so ANI-2x and MACE-OFF cover them. Do a gas-phase NH3...acetonitrile (+1-2 waters) distance scan against a QM reference first. Nothing here has been run.
> 
> ## Next steps, in order
> 1. Put the bundle in one working folder on the HPC compute node (qrsh). Check which tleap antechamber sqm sander.
> 2. bash build_system.sh system_R10_100.pdb R10_100; copy system.prmtop, system.inpcrd, system_solvated.pdb up one level; read leap.log for warnings and a total charge near 0; look at system_solvated.pdb in a viewer.
> 3. STOP_AFTER=heat2 bash run_equil.sh; then grep TEMP and Density in heat2.out (about 300 K and about 1 g/cm3).
> 4. bash run_work_test.sh heat2.rst7; settle open question 1; fix dump2csv.py to match.
> 5. Full equilibration as a batch job, then qsub qsub_pull.sh (consider shortened pulls), then dump2csv.py and jarzynski.py. Repeat for R5_100 and R10_080.
> 6. Compare the pattern and the barrier position with the SI targets. Report the percentage of bootstraps with a peak and the dissipation, not just one curve.
> 
> ## How to work with this user
> - They are new to running code on a cluster and to ML. Give literal, step-by-step instructions (what to type, where, expected output). Keep explanations short, plain, mostly prose, few bullets.
> - They question installs and tools that are not clearly needed. Say plainly what something is for and whether a lighter route exists before asking to install anything.
> - They want to run things themselves with guidance. Offer checks they can run instead of asking them to trust you.
> - Before telling them an expected output or a line count, run it. Verify numbers, geometry and artifact ids by code or against the SI.
> - Mistakes already made and fixed in this project, so do not repeat them: the probe was first placed on the outside of the cup; the paper's cap was wrongly called irregular (it is regular, spacing ~3.0 A); a wrong line count for cap_builder.py (it is 50 lines); a 1.5 kcal/mol barrier was stated too exactly (SI says "up to 1.5" for the 5 A cup); an OpenMM script was written when the user asked for AmberTools.
> - Never put passwords, keys or personal data in this file or in commands. The pitch draft discloses that Claude helped write the scripts; keep that disclosure and check the hackathon's AI-use rules.
> '''
> open("CLAUDE.md","w").write(md)
> print(len(md.splitlines()), "lines;", len(md), "bytes")

### Output 76

> 62 lines; 10903 bytes