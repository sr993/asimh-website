FILE = "outreach.html"
TITLE = "Institutional visits and outreach | ASIMH"
DESC = "Awareness events, community surveys, World Mental Health Day sessions and institutional visits to the ASIMH campus in Nadia."
items = [
 ("wmhd-2025","community.jpg",1100,575,"World Mental Health Day 2025","Community sessions on 10 October, bringing conversations about mental health into village courtyards.","Health workers speaking with a group of women seated on a mat outside village homes"),
 ("pledge","pledge.jpg",800,600,"Awareness pledge","Visitors sign the অঙ্গীকার (pledge) cloth: “I will know myself, I will understand others.”","A woman signing a white pledge cloth with red Bengali lettering"),
 ("survey","survey.jpg",800,577,"Community survey","Our field team records household responses for community mental health research.","Two researchers with a clipboard interviewing women and a child in a courtyard"),
 ("jnm","campus-group.jpg",800,600,"JNM nursing staff and teachers","Nursing staff and teachers from JNM visited the campus to learn about community mental health.","A large group of nursing students in green and yellow uniforms in front of the institute"),
]
rows = "".join(f'''<article class="grid center" id="{i}" style="padding-block:var(--s7);border-bottom:1px solid var(--line)">
  <div class="c-7"><div class="figure" style="aspect-ratio:16/10"><img src="img/{f}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></div></div>
  <div class="c-5 stack"><h2 style="font-size:clamp(26px,2.6vw,34px)">{t}</h2><p>{d}</p></div>
</article>''' for i,f,w,h,t,d,alt in items)
BODY = f'''
<header class="page-head"><div class="wrap" data-enter>
  <p class="crumb"><a href="index.html">Home</a> / Outreach</p>
  <h1>Institutional visits and outreach</h1>
  <p class="lead">Out in the villages and on our campus: awareness events, field research and visits from colleges and hospitals.</p>
</div></header>
<section class="band" style="padding-top:0" aria-label="Engagements">
  <div class="wrap">{rows}</div>
</section>
<section class="band band--tint" aria-labelledby="visit">
  <div class="wrap help-strip">
    <strong id="visit">Planning a visit for your institution?</strong>
    <a class="btn btn--primary" href="get-involved.html#contact">Arrange a visit</a>
  </div>
</section>
'''
