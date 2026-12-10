FILE = "get-involved.html"
TITLE = "Get help, volunteer or donate | ASIMH"
DESC = "Contact ASIMH for mental health support, volunteer with our outreach in Nadia, or support our work with a donation."
BODY = f'''
<header class="page-head"><div class="wrap" data-enter>
  <p class="crumb"><a href="index.html">Home</a> / Get involved</p>
  <h1>Get help, give help</h1>
  <p class="lead">Whether you need support, want to volunteer, or can help fund our work, we would like to hear from you.</p>
</div></header>

<section class="band" id="help" aria-labelledby="help-h">
  <div class="wrap grid">
    <div class="c-8 stack">
      <h2 id="help-h">Reach out for support</h2>
      <p class="lead">If you or someone in your family is struggling, call or write to us. We will talk with you about care, rehabilitation and support close to home.</p>
      <ul class="contact">
        <li>{ICON["phone"]}<div><a class="link" href="{PHONE_HREF}">{PHONE}</a></div></li>
        <li>{ICON["mail"]}<div><a class="link" href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{ICON["pin"]}<div>{ADDR}</div></li>
      </ul>
    </div>
  </div>
</section>

<section class="band band--tint" id="volunteer" aria-labelledby="vol-h">
  <div class="wrap grid center">
    <div class="c-6"><div class="figure" style="aspect-ratio:4/3"><img src="img/survey.jpg" alt="ASIMH field team talking with women in a village courtyard" width="800" height="577" loading="lazy"></div></div>
    <div class="c-6 stack">
      <h2 id="vol-h">Volunteer with us</h2>
      <p>Students, teachers, health workers and caregivers help us run awareness events, community surveys and training sessions across Nadia. Tell us what you can offer and when.</p>
      <p><a class="btn btn--primary" href="#contact">Offer your time</a></p>
    </div>
  </div>
</section>

<section class="band band--mustard" id="donate" aria-labelledby="don-h">
  <div class="wrap grid">
    <div class="c-6 stack">
      <h2 id="don-h">Support mental health in rural Bengal</h2>
      <p style="font-size:19px">Your help means the world to us. Donations fund training for community health workers, awareness programmes in schools and villages, and follow-up care for families.</p>
    </div>
    <div class="c-6 stack">
      <p>To donate, write to us and we will send our bank and UPI details along with a receipt.</p>
      <div class="actions"><a class="btn btn--primary" href="mailto:{EMAIL}?subject=Donation%20to%20ASIMH">{ICON["heart"]}Ask how to donate</a></div>
    </div>
  </div>
</section>

<section class="band" id="contact" aria-labelledby="contact-h">
  <div class="wrap grid">
    <div class="c-5 stack">
      <h2 id="contact-h">Write to us</h2>
      <p class="lead">For support, volunteering, institutional visits, research partnerships or donations.</p>
    </div>
    <form class="c-7 form" id="contact-form" novalidate>
      <div class="field"><label for="name">Your name</label><input id="name" name="name" autocomplete="name" required><span class="err" id="name-err" aria-live="polite"></span></div>
      <div class="field"><label for="email">Your email</label><input id="email" name="email" type="email" autocomplete="email" required><span class="err" id="email-err" aria-live="polite"></span></div>
      <div class="field"><label for="topic">About</label><select id="topic" name="topic"><option>Support</option><option>Volunteering</option><option>Institutional visit</option><option>Research partnership</option><option>Donation</option></select></div>
      <div class="field"><label for="message">Message</label><textarea id="message" name="message" required></textarea><span class="err" id="message-err" aria-live="polite"></span></div>
      <div><button class="btn btn--primary" type="submit">Send message</button></div>
      <p class="form-note" id="form-status" aria-live="polite">This opens your email app with the message ready to send to {EMAIL}.</p>
    </form>
  </div>
</section>
'''
