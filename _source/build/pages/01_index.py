FILE = "index.html"
TITLE = "Amal Som Institute of Mental Health (ASIMH) | Community mental health in Nadia, West Bengal"
DESC = "ASIMH provides community-based mental health care, training, awareness and research from its campus in Teghari Village, Nadia, West Bengal."
A = ICON["arrow"]
BODY = f'''
<a class="notice" href="events.html" data-until="2027-01-03T16:00:00+05:30"><span class="wrap"><b>MANAS MELA 2027</b><span>3rd January, Sunday, at the Manas campus</span><u>Event details</u></span></a>
<section class="hero2" aria-labelledby="h1">
  <div class="wrap hero2-grid">
    <div class="hero2-copy" data-enter>
      <h1 id="h1">Community mental health care in rural Nadia, West Bengal</h1>
      <p class="lead">Caring for minds, restoring lives, building hope. We offer care, rehabilitation, training and awareness to families in their own villages, from our campus in Teghari.</p>
      <div class="actions">
        <a class="btn btn--primary" href="{PHONE_HREF}">{ICON["phone"]}Call {PHONE}</a>
        <a class="btn btn--ghost" href="get-involved.html">Support our work</a>
      </div>
      <p class="hero-meta"><span>{ICON["pin"]}Teghari Village, Madanpur, Nadia</span><span>{ICON["mail"]}{EMAIL}</span></p>
    </div>
    <div class="hero2-car">
      <div class="car-head">
        <h2 id="eng-h" class="car-title">Latest campus engagements</h2>
        <div class="car-ctrl">
        <button class="car-btn" type="button" data-car="prev" aria-label="Previous event"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg></button>
        <button class="car-btn" type="button" data-car="play" aria-label="Pause slideshow" aria-pressed="false"><svg class="i-pause" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6.5" y="5" width="3.5" height="14" rx="1"/><rect x="14" y="5" width="3.5" height="14" rx="1"/></svg><svg class="i-play" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg></button>
        <button class="car-btn" type="button" data-car="next" aria-label="Next event"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button>
      </div>
      </div>
      <div class="carousel" data-autoplay="off" role="region" aria-roledescription="carousel" aria-labelledby="eng-h" tabindex="0">
      <a class="slide" href="events.html" aria-roledescription="slide" aria-label="1 of 6">
        <div class="figure slide-art slide-event"><span>MANAS MELA<br>2027</span></div>
        <p class="meta">3rd January, Sunday · Event</p><h3>Join the discussion on school mental health</h3>
      </a>
      <a class="slide" href="outreach.html#wmhd-2025" aria-roledescription="slide" aria-label="2 of 6">
        <div class="figure"><img src="img/community.jpg" alt="Health workers speaking with village women seated on a mat" loading="lazy" width="1100" height="575"></div>
        <p class="meta">October 2025 · Community session</p><h3>World Mental Health Day 2025</h3>
      </a>
      <a class="slide" href="outreach.html#pledge" aria-roledescription="slide" aria-label="3 of 6">
        <div class="figure"><img src="img/pledge.jpg" alt="A woman signing the pledge cloth at an awareness event" loading="lazy" width="800" height="600" style="object-position:50% 30%"></div>
        <p class="meta">Awareness</p><h3>Signing the অঙ্গীকার pledge</h3>
      </a>
      <a class="slide" href="outreach.html#jnm" aria-roledescription="slide" aria-label="4 of 6">
        <div class="figure"><img src="img/campus-group.jpg" alt="Nursing students and teachers in front of the institute" loading="lazy" width="800" height="600"></div>
        <p class="meta">Institutional visit</p><h3>JNM nursing staff and teachers visit the campus</h3>
      </a>
      <a class="slide" href="outreach.html#survey" aria-roledescription="slide" aria-label="5 of 6">
        <div class="figure"><img src="img/survey.jpg" alt="Field researchers interviewing women in a village courtyard" loading="lazy" width="800" height="577"></div>
        <p class="meta">Research</p><h3>Community mental health survey</h3>
      </a>
      <a class="slide" href="journal-world-mental-health-day-2026.html" aria-roledescription="slide" aria-label="6 of 6">
        <div class="figure slide-art" lang="bn"><span>বিশ্ব মানসিক<br>স্বাস্থ্য দিবস ২০২৬</span></div>
        <p class="meta">October 2026 · Journal</p><h3>World Mental Health Day 2026: Real Voices, Real Change</h3>
      </a>
    </div>
      <div class="car-foot">
        <div class="dots" role="group" aria-label="Choose engagement"></div>
        <a class="link" href="outreach.html">See all</a>
      </div>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="who">
  <div class="wrap grid center">
    <div class="c-6 stack">
      <h2 id="who">An institute built around the community</h2>
      <p class="lead">Amal Som Institute of Mental Health (ASIMH) is an autonomous, community-based mental health institution committed to making care accessible, humane and inclusive.</p>
      <p class="measure">Rooted in decades of grassroots experience, we train non-specialists, run awareness programmes and study what works, so that people get support where they live, not only in distant hospitals.</p>
      <p><a class="link" href="about.html">Read our mission</a></p>
    </div>
    <div class="c-6"><div class="figure sketch"><img src="img/manas-sketch.jpg" alt="Hand-drawn elevation of the MANAS Knowledge and Training Centre for Community Mental Health" width="800" height="331" loading="lazy"></div></div>
  </div>
</section>

<section class="band band--tint" aria-labelledby="work">
  <div class="wrap">
    <div class="grid" style="margin-bottom:var(--s7)">
      <h2 id="work" class="c-6">What we do</h2>
      <p class="lead c-6">Practical, inclusive and sustainable approaches that strengthen mental health care at the community level.</p>
    </div>
    <div class="rows">
      <article class="row"><div><h3>Mental health support</h3><p class="who">For individuals and families</p></div><p>Community-based mental health services that put dignity, continuity of care and social inclusion first.</p></article>
      <article class="row"><div><h3>Training and capacity building</h3><p class="who">For teachers, health workers, students, caregivers</p></div><p>We train teachers, community leaders, health workers, students, caregivers and recovered persons to identify, support and respond to mental health needs in their own communities.</p></article>
      <article class="row"><div><h3>Awareness and advocacy</h3><p class="who">For schools, villages and the public</p></div><p>Workshops, outreach programmes and educational initiatives that build mental health information literacy and reduce stigma.</p></article>
      <article class="row"><div><h3>Research and field studies</h3><p class="who">With national and international partners</p></div><p>Community mental health surveys and research with national and international academic institutions, to strengthen evidence-based practice.</p></article>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="origin">
  <div class="wrap origin">
    <img class="portrait" src="img/amal-som.jpg" alt="Portrait of Amal Som" width="600" height="600" loading="lazy">
    <div class="stack">
      <h2 id="origin">Our model: the family care of Geel, Belgium</h2>
      <p class="lead">For centuries, families in Geel, Belgium have welcomed people living with mental illness into their homes and daily life.</p>
      <p class="measure">Amal Som, one of our founding fathers, saw in Geel a model for Bengal: care that combines treatment with acceptance, belonging and a place in community life. That idea shapes everything we do on the Manas campus.</p>
      <p><a class="link" href="our-story.html">Read our story</a></p>
    </div>
  </div>
</section>



<section class="band" aria-labelledby="journal">
  <div class="wrap stack">
    <h2 id="journal">Latest from our journal</h2>
    <a class="article-card" href="journal-world-mental-health-day-2026.html">
      <div class="figure" style="background:var(--leaf);display:grid;place-items:center;color:var(--mustard)"><span style="font:400 clamp(28px,3vw,40px)/1.2 var(--f-bangla);padding:24px;text-align:center" lang="bn">বিশ্ব মানসিক<br>স্বাস্থ্য দিবস ২০২৬</span></div>
      <div class="stack" style="--gap:12px">
        <p class="meta">Dr. Jyotirmoy Samajder, MD · 8 October 2026 · in Bengali</p>
        <h3 lang="bn">বিশ্ব মানসিক স্বাস্থ্য দিবস ২০২৬: বাস্তব অভিজ্ঞতা ও কণ্ঠস্বরের মাধ্যমে পরিবর্তনের নতুন দিগন্ত</h3>
        <p class="small">Why this year’s theme, “Lived Experiences Heard: Real Voices, Real Change”, matters for care and policy.</p>
      </div>
    </a>
  </div>
</section>

<section class="band band--leaf" aria-labelledby="involve">
  <div class="wrap">
    <div class="grid" style="margin-bottom:var(--s7)">
      <h2 id="involve" class="c-7">Get support, volunteer or donate</h2>
      <p class="lead c-5" style="align-self:end">You can make a difference. You didn’t come this far to stop.</p>
    </div>
    <div class="ways">
      <div class="way"><h3>Reach out for support</h3><p>Talk to us about care for yourself or someone in your family.</p><a class="btn btn--mustard" href="{PHONE_HREF}">{ICON["phone"]}Call us</a></div>
      <div class="way"><h3>Volunteer with us</h3><p>Join our outreach, awareness and training work in Nadia.</p><a class="btn btn--ghost" href="get-involved.html#volunteer">Join as a volunteer</a></div>
      <div class="way"><h3>Support mental health</h3><p>Your gift helps us train community workers and reach more families.</p><a class="btn btn--ghost" href="get-involved.html#donate">Donate to ASIMH</a></div>
    </div>
  </div>
</section>
'''
