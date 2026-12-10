FILE = "about.html"
TITLE = "About ASIMH | Mission, vision and how we work"
DESC = "ASIMH is an autonomous institute strengthening community mental health in India through training, research and information."
C = ICON["check"]
mission = [
 "Strengthen community mental health services by training non-specialists, caregivers, educators and community members",
 "Promote task-shifting and task-sharing models supported by professional supervision",
 "Generate and share reliable mental health information for individuals, institutions and communities",
 "Conduct community-oriented research that informs policy, practice and mental health planning",
 "Foster collaboration among academic institutions, civil society organisations and international bodies",
]
ticks = "".join(f"<li>{C}<span>{m}</span></li>" for m in mission)
BODY = f'''
<header class="page-head"><div class="wrap" data-enter>
  <p class="crumb"><a href="index.html">Home</a> / About</p>
  <h1>A future where mental health care is inclusive, community-driven and humane</h1>
  <p class="lead">Amal Som Institute of Mental Health (ASIMH) is an autonomous institution dedicated to strengthening community mental health through training, research and information dissemination.</p>
</div></header>

<section class="band" aria-labelledby="who">
  <div class="wrap grid center">
    <div class="c-6"><div class="figure" style="aspect-ratio:4/3"><img src="img/campus-group.jpg" alt="Students and staff in front of the Amal Som Institute of Mental Health building" width="800" height="600"></div></div>
    <div class="c-6 stack">
      <h2 id="who">Who we are</h2>
      <p>Rooted in decades of grassroots experience, ASIMH works to make mental health care accessible, inclusive and sustainable, particularly for underserved rural and semi-urban communities in India.</p>
      <p>The Institute believes that mental health care must be accessible, community-oriented and sustainable. It puts non-specialists, families and community members at the centre of care delivery.</p>
    </div>
  </div>
</section>

<section class="band band--leaf" aria-labelledby="mission">
  <div class="wrap grid">
    <div class="c-5 stack">
      <h2 id="mission">Our mission</h2>
      <p class="lead">To bridge the mental health treatment gap in India through community-based, sustainable and evidence-informed approaches.</p>
    </div>
    <div class="c-7"><ul class="ticks">{ticks}</ul></div>
  </div>
</section>

<section class="band" aria-labelledby="vision">
  <div class="wrap grid">
    <h2 id="vision" class="c-5">Our vision</h2>
    <p class="c-7" style="font:500 clamp(22px,2.4vw,30px)/1.4 var(--f-display);letter-spacing:-.01em">An inclusive, community-driven mental health ecosystem where quality care, knowledge and support reach everyone, whatever their geography, income or access to specialists.</p>
  </div>
</section>

<section class="band band--tint" aria-labelledby="how">
  <div class="wrap">
    <h2 id="how" style="margin-bottom:var(--s7)">How we work</h2>
    <div class="pillars">
      <div><h3>Information</h3><p>Building a comprehensive mental health information and resource centre, open to professionals and the public.</p></div>
      <div><h3>Training</h3><p>Structured certificate and diploma programmes for community mental health workers, educators and caregivers.</p></div>
      <div><h3>Research</h3><p>Community surveys and collaborative research with national and international mental health organisations, to inform policy and practice.</p></div>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="next">
  <div class="wrap help-strip">
    <strong id="next">Want to partner with us on training or research?</strong>
    <a class="btn btn--primary" href="get-involved.html#contact">Write to us</a>
  </div>
</section>
'''
