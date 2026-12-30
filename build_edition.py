#!/usr/bin/env python3
"""Build the Dec 30, 2026 NS-Fluid edition: stories.json, 10 article pages,
index.html wiring (real article links + real story art), sitemap."""
import json, re, html, os

ROOT = os.path.dirname(os.path.abspath(__file__))

STORIES = [
 dict(
  id="cuba-summit-florida", position="hero", section="world", category="World",
  headline="Trump Hosts Latin Leaders in Florida a Day After Cuba Strike",
  deck="A day after the strike on Cuba, Trump gathered Latin leaders at Mar-a-Lago to launch a 'Shield of the Americas' — with Havana offered a deal under a 20% oil tariff.",
  author="New York Times", bureau="NS-Fluid Desk", timestamp="2026-12-29T23:00:00Z",
  status="turning", views=41200,
  ns_index=dict(total=88, impact=92, reach=90, velocity=86, resonance=84, urgency=90),
  image="assets/stories/cuba-summit-florida.webp",
  image_color="linear-gradient(135deg,#1a2d5a,#0d1b3e)",
  source_name="The New York Times",
  source_url="https://www.nytimes.com/2026/12/29/world/americas/cuba-us-strike-trump-latin-american-leaders.html",
  body=[
   "A day after the U.S. strike on Cuba — which followed U.S. forces removing Nicolás Maduro in Venezuela and seizing Cuba's oil supplies — President Trump gathered Latin American leaders at Mar-a-Lago, among them Argentina's Javier Milei, Paraguay's Santiago Peña, Bolivia's Rodrigo Paz, Ecuador's Daniel Noboa and Venezuela's María Corina Machado. The gathering was staged to show unity after the Cuba and Venezuela operations, and included a signing ceremony for a 'Shield of the Americas' defense partnership.",
   "Trump called the day 'a beautiful day' and said it was 'great to have a country that's now free,' referring to Venezuela. Cuba's president, Miguel Díaz-Canel, was described as effectively trapped on the island, with the U.S. offering him 'an opportunity to make a deal.' Trump said 'we'd be willing to do something' if he refused, while stopping short of promising direct U.S. military action against him.",
   "U.S. officials said a 20 percent U.S. tariff on oil sales to Cuba would make it harder for the island to buy food and fuel. Analyst William LeoGrande warned the pressure could drive more migration to Florida. The meeting, the Times reported, was not without tension. This account is based on the opening of the Times' report; the story is developing.",
  ]),
 dict(
  id="medicare-pharmacist-coverage", position="side", section="us-news", category="Health",
  headline="Medicare Will Now Pay for Pharmacist-Provided Care",
  deck="Medicare Part B will cover certain testing and treatment services from pharmacists where state law allows — a first, under a law the profession chased for decades.",
  author="PR Newswire · APhA", bureau="NS-Fluid Desk", timestamp="2026-12-30T04:09:00Z",
  status="settled", views=15800,
  ns_index=dict(total=76, impact=78, reach=72, velocity=70, resonance=80, urgency=74),
  image="assets/stories/medicare-pharmacist-coverage.webp",
  image_color="linear-gradient(135deg,#14301e,#0d1b3e)",
  source_name="PR Newswire / American Pharmacists Association",
  source_url="https://www.prnewswire.com/news-releases/president-trump-signs-landmark-law-establishing-medicare-coverage-for-pharmacist-provided-care-302976202.html",
  body=[
   "President Trump has signed the Health Care Extenders and Improvement Act (H.R. 11321) into law, establishing Medicare Part B coverage for certain testing and treatment services provided by pharmacists where state law allows. The provisions come from the Main Street Pharmacy Access Act.",
   "The American Pharmacists Association called the signing one of the most significant advocacy victories in its nearly 175-year history. Pharmacists have sought Medicare recognition for the care they provide for decades, with pharmacy organizations and champions in both chambers of Congress behind the push.",
   "'Coverage of select pharmacist services under Medicare is a good start to addressing the challenges seniors face given the shortage of primary care providers in the U.S.,' said APhA CEO Michael D. Hogue. The association thanked House and Senate leaders for passing the legislation in bipartisan fashion.",
  ]),
 dict(
  id="medicaid-work-requirements-2027", position="side", section="politics", category="Politics",
  headline="Millions Could Lose Medicaid in 2027 — Over Paperwork",
  deck="From 2027, some 24 million Medicaid adults must prove 80 hours a month of work, study or volunteering — and the CBO says paperwork alone could leave 5 million uninsured by 2034.",
  author="Infobae", bureau="NS-Fluid Desk", timestamp="2026-12-29T18:00:00Z",
  status="settled", views=27400,
  ns_index=dict(total=82, impact=88, reach=80, velocity=74, resonance=86, urgency=80),
  image="assets/stories/medicaid-work-requirements-2027.webp",
  image_color="linear-gradient(135deg,#2d1a3e,#0d1b3e)",
  source_name="Infobae",
  source_url="https://www.infobae.com/estados-unidos/2026/12/29/millones-podrian-perder-medicaid-en-2027-que-deberan-demostrar-para-conservar-la-cobertura",
  body=[
   "Millions of Medicaid adults could lose coverage in 2027 because new federal rules will require them to prove at least 80 hours a month of work, study, training or volunteering — or earnings of at least $580 a month. The requirement, part of the One Big Beautiful Bill Act signed in 2025, applies to Medicaid-expansion beneficiaries in 42 states plus the District of Columbia; about 24 million people will be subject to it, per KFF Health News.",
   "The Congressional Budget Office estimates the requirement would leave more than 5 million people uninsured by 2034 — many not because they fail to qualify, but because they fail to prove it. Exemptions exist for people considered medically vulnerable and those caring for children under 13, but they are not automatic: beneficiaries must supply medical documents, income data or other proof. In Michigan alone, officials must review about 650,000 beneficiaries.",
   "The article closes with practical advice: keep pay stubs, study certificates, volunteer-hour records, medical documentation and state notices, check the contact details on your Medicaid account, and respond within deadlines — because in 2027, proving the activity, or that an exemption applies, 'will be decisive to keep coverage.' Rural hospital leaders warn the law's payment changes will squeeze them hard; one Michigan CEO put it bluntly: 'We have to stop the bleeding right now.'",
  ]),
 dict(
  id="social-security-cola-january", position="side", section="economy", category="Economy",
  headline="Social Security's 3.6% Raise Hits January Payments",
  deck="The 3.6% cost-of-living raise lifts the average benefit about $75 a month — and rising prices and premiums are waiting to take most of it back.",
  author="FinanceBuzz via AOL", bureau="NS-Fluid Desk", timestamp="2026-12-29T15:00:00Z",
  status="settled", views=22100,
  ns_index=dict(total=78, impact=80, reach=84, velocity=72, resonance=82, urgency=70),
  image="assets/stories/social-security-cola-january.webp",
  image_color="linear-gradient(135deg,#1a2030,#0d1018)",
  source_name="FinanceBuzz (via AOL)",
  source_url="https://financebuzz.com/news/social-security-raise-high-yield-savings",
  body=[
   "A 3.6% Social Security cost-of-living adjustment takes effect in January — up from 2.8% in 2026 and the largest since the 8.7% increase of 2023. The average retirement benefit rises from $2,071.95 to about $2,146.55 a month, a gain of roughly $75 a month, or about $900 a year.",
   "The catch, the article argues, is that the extra money is largely eaten before it arrives. The 2027 COLA is calculated from 2026 prices, so it never captures 2027 inflation, and about 40% of retirees rely on Social Security for 90% or more of their income. Medicare Part B premiums and a higher Part B deductible take a further bite out of the raise.",
   "Its prescription: don't spend the increase — park it. High-yield savings accounts pay 5.6–5.9%, against 0.42% for ordinary savings, and the piece calculates that $75 a month at 5.9% grows to about $945 in a year and roughly $3,020 in three. 'A January payment does not have to be the end of the story,' it concludes. 'It can be the start of something bigger.' The guidance is educational, not professional advice.",
  ]),
 dict(
  id="kidney-disease-holiday", position="grid", section="science", category="Health",
  headline="Kidney Disease Does Not Take a Holiday",
  deck="The Bahamas Kidney Association's president has a message for the festive season: keep every treatment, watch the salt, and check on the people who dialyze.",
  author="The Nassau Guardian", bureau="NS-Fluid Desk", timestamp="2026-12-25T19:25:00Z",
  status="settled", views=9600,
  ns_index=dict(total=71, impact=66, reach=64, velocity=58, resonance=88, urgency=60),
  image="assets/stories/kidney-disease-holiday.webp",
  image_color="linear-gradient(135deg,#0d3028,#0d1b3e)",
  source_name="The Nassau Guardian",
  source_url="https://news.google.com/rss/articles/CBMi4AFBVV95cUxQUVlndEMwbEJtUE5XTnN6X1hRZ0FfQWROTl9OXzNHZmdUNnUySDlucVA0V0syamVyZ3hfclg4d3I5VjRkV01EOVA2M29vMlRTSWVESU4tRTl6YUFQQkRDZU4wdTJad0hXdXp0anZyblJiUVFpNkNxQkFnejItUU9UbnhpaWR5S1haODBBQVR4U295OUZyejZ2OXhWajhkclc4Q0V1T3lSTHdtTE8xSDRDVHZSMXJ1WGQ2dUpsTTktcVFKbExsdmNoZmlaRmxsYjZBY1dzYkhqMkh0VTluLW9HWg?oc=5",
  body=[
   "'Kidney disease does not take a holiday. It does not pause for celebrations or rest while we travel.' That is the message from Tamika Roberts, president of the Bahamas Kidney Association, urging people with kidney disease not to let the festive season — heavy meals, alcohol, missed medication and skipped dialysis — undo their care.",
   "Renal dietitian Tricia Storr, who has worked with dialysis patients for over 15 years, warned against large portions, excess salt and alcohol, recommending smaller portions, lean meat, and herbs and spices instead of salt. People on dialysis were advised to keep their scheduled treatments, including over the holidays, and to consider home dialysis if travelling.",
   "The association also runs a Facebook support group and says education can help people with kidney disease 'live fuller, healthier lives.' Roberts urged readers to check on friends and relatives on dialysis, and to consider being a living kidney donor — and, for those not yet on dialysis, to manage their other conditions too. 'Your kidneys will thank you for it.'",
  ]),
 dict(
  id="ai-embedded-hiring", position="list", section="politics", category="Politics",
  headline="AI to Become 'Increasingly Embedded' in Hiring",
  deck="IrishJobs says 78% of recruiters are already using AI tools — and the technology is set to sink deeper into every stage of hiring.",
  author="Independent.ie · IrishJobs", bureau="NS-Fluid Desk", timestamp="2026-12-30T06:00:00Z",
  status="rising", views=11300,
  ns_index=dict(total=68, impact=70, reach=72, velocity=76, resonance=68, urgency=66),
  image="assets/stories/ai-embedded-hiring.webp",
  image_color="linear-gradient(135deg,#1a1a40,#0d0d20)",
  source_name="The Irish Independent (Independent.ie)",
  source_url="https://www.independent.ie/business/ai-to-become-increasingly-embedded-in-hiring-process-as-employers-compete-for-talent/a/166836034.html",
  body=[
   "Artificial intelligence is set to become 'increasingly embedded' in the hiring process as employers compete for talent, according to IrishJobs — which says 78% of recruiters are already using AI tools.",
   "This is a developing brief. NS-Fluid is publishing the finding as reported, and will expand this page with the survey's full detail. For job seekers, the direction of travel is already clear: the first reader of an application is now, more often than not, a machine.",
  ]),
 dict(
  id="ai-agent-2fa-audit", position="grid", section="technology", category="Technology",
  headline="Who Pulled That Code? Auditing Which AI Agent Requested Which 2FA Code",
  deck="When five agents share one two-factor seed, every sign-in looks the same. A broker pattern gives each agent its own grant — and a log of every code it ever pulled.",
  author="Team2FA · DEV", bureau="NS-Fluid Desk", timestamp="2026-12-30T07:14:00Z",
  status="settled", views=8700,
  ns_index=dict(total=74, impact=72, reach=66, velocity=64, resonance=84, urgency=62),
  image="assets/stories/ai-agent-2fa-audit.webp",
  image_color="linear-gradient(135deg,#0d2030,#081015)",
  source_name="DEV Community (Team2FA)",
  source_url="https://dev.to/team2fa/who-pulled-that-code-auditing-which-ai-agent-requested-which-2fa-code-4hg9",
  body=[
   "Here is a question worth asking of anyone running AI agents: do you audit which agent requested which two-factor code? If your agents log in to accounts with a shared TOTP secret sitting in an environment file, the honest answer is no — five agents sharing one seed generate the same six digits, the login history shows five identical sign-ins, and when something goes wrong at 3 a.m. you cannot say which agent did it, or cut one off without re-enrolling the account for all of them.",
   "The fix offered here is a broker pattern: agents never hold seeds. A broker holds them, each agent gets its own scoped grant — one agent, one identity, one grant — and every request is logged with the agent's identity, including the refusals. The article ships stdlib-only Python for the broker and a review script that flags four patterns: off-schedule pulls, out-of-scope requests, bursts of requests, and the one that should never appear — a code issued after an agent was revoked.",
   "The rollout is ten minutes of discipline: inventory every account an agent signs into and where its seed lives, re-enroll each account's 2FA into the broker, scope one grant per agent, read the log weekly, and prove revocation works by testing it. The author is candid about the sketch's limits — production use needs encryption at rest, real agent authentication, and an append-only log — and discloses a stake in a hosted tool that does the same thing.",
  ]),
 dict(
  id="korea-ai-jobs-youth", position="opinion", section="opinion", category="Analysis",
  headline="South Korea Will Pay Firms $40,000 to Hire Young Workers Into AI Jobs",
  deck="Seoul will pay firms up to $40,000 per young hire in an AI role, plus a $10 billion fund for young founders, as youth unemployment climbs.",
  author="Business Insider", bureau="NS-Fluid Desk", timestamp="2026-12-30T04:37:00Z",
  status="settled", views=10400,
  ns_index=dict(total=73, impact=74, reach=70, velocity=68, resonance=76, urgency=70),
  image="assets/stories/korea-ai-jobs-youth.webp",
  image_color="linear-gradient(135deg,#2d1020,#180810)",
  source_name="Business Insider",
  source_url="https://www.businessinsider.com/south-korea-offering-money-young-people-first-ai-job-2026-12",
  body=[
   "South Korea will pay employers up to 60 million won (about $40,000) over three years for each unemployed person aged 15–34 they hire into an artificial intelligence role, as the government moves on two crises at once: youth unemployment and the AI jobs upheaval.",
   "The jobs must be in AI-specific areas — product development, service development, strategy, data, infrastructure, or ethics and policy — at at least 35 hours a week, developing and operating AI services. The government adds 10 million won (about $6,700) per company for training, recruitment and mentoring, and the Korea Employment Information Service will help match seekers with employers. Youth unemployment (ages 15–29) rose to 5.4% in November, and President Lee Jae-myung also announced a 15 trillion won (US$10 billion) fund offering young founders loans up to about $67,000 at 1.2% interest.",
   "The article ends with a caution against simple generational stories: an Anthropic paper found AI use raises younger workers' productivity by 32% but older workers' by only 4.6% — while a study of 30,000 users of the Chinese AI app Doubao found workers aged 50 and older 'benefit more than those in their 20s and 30s,' including faster pay rises.",
  ]),
 dict(
  id="florida-housing-2027", position="opinion", section="opinion", category="Analysis",
  headline="Is the Housing Market Headed for a Recession in 2027?",
  deck="Economists expect 1.3% price growth and no 2008-style crash in 2027 — just a slow, flat market that squeezes first-time buyers hardest.",
  author="South Florida Reporter", bureau="NS-Fluid Desk", timestamp="2026-12-29T14:00:00Z",
  status="settled", views=16900,
  ns_index=dict(total=77, impact=78, reach=76, velocity=66, resonance=80, urgency=72),
  image="assets/stories/florida-housing-2027.webp",
  image_color="linear-gradient(135deg,#1a3020,#0d1810)",
  source_name="South Florida Reporter",
  source_url="https://news.google.com/rss/articles/CBMirgFBVV95cUxNVUQ1Ulpvcm5IWHQ0WWh5WXN3TFBFODItOERvTGREbEhuRC1zdDBXUFBBelJ3ZVR1c0loZ2hRUlF5aHZYSl9yZl9mVTBldmhqazJYYndrWWdwRzJMZk4ydy10ZlluRkpTcTBLQUNHa2lCbTU1WkxuNlpNNnk2RzdYVG90WGtZT2dJZzE0dEgyazJuWFh5Sy11c2JKT01BWGhCdllRU1M5ZGtSUS1rOXc?oc=5",
  body=[
   "Experts do not expect a 2008-style housing crash in 2027. What they expect is duller and, for first-time buyers, nearly as hard: a slow, flat market of low affordability and possible mild recession. A Bankrate survey of 12 economists and housing analysts expects 2027 home-price growth of just 1.3%, down from about 2% in 2026, with existing-home sales rising 2.1% to 4.2 million.",
   "The arithmetic underneath is brutal. Average U.S. home prices run $410,000–$480,000 — $425,000–$525,000 in South Florida — while a median household income of $80,000–$90,000 would need to be $125,000–$130,000 to comfortably afford a $430,000–$440,000 home. Realtor.com's Jiayi Xu expects prices to actually fall 0.9% in 2027 with mortgage rates averaging 6.2%; Capital Economics notes a 1% decline is 'an outright recession scenario' only if rates stay high — and that 2008 involved 'years of bad lending,' which this market does not.",
   "The named risks: mortgage rates above 6%, a softening labour market (each 1% rise in unemployment adds about 5,000 foreclosures a month), the $39 trillion federal debt, and a possible 10–20% correction in the AI sector. The advice to buyers is unglamorous — 'check your credit score, budget, and set expectations' — and the verdict is the headline: a crash is unlikely, a slow flat market is the base case, and a recession would make it worse.",
  ]),
 dict(
  id="korea-right-to-human", position="grid", section="technology", category="Technology",
  headline="Sorry, AI. Korea Says Humans Can Hang Up",
  deck="From January 22, 2027, South Koreans gain a world-first 'right to human': refuse the AI, demand a person, object to the machine's decision.",
  author="The Korea Herald", bureau="NS-Fluid Desk", timestamp="2026-12-30T03:00:00Z",
  status="settled", views=19700,
  ns_index=dict(total=81, impact=84, reach=78, velocity=72, resonance=86, urgency=78),
  image="assets/stories/korea-right-to-human.webp",
  image_color="linear-gradient(135deg,#1a2d5a,#0d1b3e)",
  source_name="The Korea Herald",
  source_url="https://www.koreaherald.com/article/10984488",
  body=[
   "South Korea's AI Basic Act, in force from January 22, 2027, will give people the right to refuse AI responses and demand a human — and to object to decisions an AI made about them. The article calls it a 'right to human,' and a world first. Companies must disclose when a user is dealing with an AI, state the scope of the system's decision-making and how it works, and offer human alternatives. Non-compliance can be fined up to 30 million won (about $20,000).",
   "The law answers concrete harm. AI voice phishing, aimed mainly at the elderly, rose from 5.8 billion won in losses in 2024 to 37.7 billion in 2025 — the average victim's loss rose from 33,000 won to 210,000 — and an AI-generated video of the president circulated in 2025, prompting the country's first deepfake law. Meanwhile many service centres already use AI to deflect customers, and call-centre workers at firms like LG CNS fear for their jobs; about 20% of the workforce is over 50.",
   "Seoul is also building a $1 billion AI fund to help companies adopt the technology, and considering a 'right to disconnect' law. The government will release a comprehensive response plan in 2027. The Basic Act, the article concludes, is 'just the beginning' — the real test is whether the law can keep up with the pace of AI development.",
  ]),
]

TICKER = [
 "Trump hosts Latin leaders in Florida a day after Cuba strike",
 "Medicare to cover pharmacist-provided care under new law",
 "Medicaid work rules could leave 5 million uninsured by 2034, CBO says",
 "Social Security's 3.6% raise hits January payments",
 "Korea's AI Basic Act grants a 'right to human' from Jan 22",
 "Economists: no housing crash in 2027 — a slow, flat market instead",
]

# B1 guard (audit 2026-12-30): the live channel's text filter dies on a raw
# "%", so no text this generator emits may contain one — spell it out in the
# ticker, headlines, decks, and body text at the source.
def _no_pct(obj):
    if isinstance(obj, str):
        return obj.replace("%", " percent")
    if isinstance(obj, list):
        return [_no_pct(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _no_pct(v) for k, v in obj.items()}
    return obj

TICKER = _no_pct(TICKER)
STORIES = _no_pct(STORIES)

def esc(t): return html.escape(t, quote=True)

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{headline} — NS-Fluid</title>
<meta name="description" content="{deck}">
<link rel="icon" type="image/png" href="../assets/logo-ns-fluid.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Oswald:wght@400;500;600;700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap" rel="stylesheet">
<style>
  :root {{ --navy:#0d1b3e; --navy-mid:#1a2d5a; --crimson:#b31b2e; --gold:#c9a84c; --gold-light:#e8c96a; --ink:#1c2434; --muted:#5a6577; }}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ font-family:'Source Serif 4', Georgia, serif; color:var(--ink); background:#f7f4ec; }}
  .topbar {{ background:var(--navy); border-bottom:3px solid var(--gold); }}
  .topbar-in {{ max-width:860px; margin:0 auto; padding:14px 20px; display:flex; align-items:center; gap:14px; }}
  .topbar img {{ width:44px; height:44px; }}
  .brand {{ font-family:'Oswald',sans-serif; font-weight:700; letter-spacing:.14em; color:#fff; font-size:20px; text-transform:uppercase; }}
  .brand span {{ color:var(--gold); }}
  .back {{ margin-left:auto; font-family:'Oswald',sans-serif; font-size:12px; letter-spacing:.12em; text-transform:uppercase; color:var(--gold-light); text-decoration:none; }}
  .back:hover {{ color:#fff; }}
  nav {{ background:var(--navy-mid); border-bottom:2px solid var(--gold); position:sticky; top:0; z-index:100; box-shadow:0 2px 20px rgba(0,0,0,.4); }}
  .nav-inner {{ max-width:1400px; margin:0 auto; padding:0 24px; display:flex; align-items:center; justify-content:space-between; }}
  .nav-logo {{ font-family:'Oswald',sans-serif; font-weight:700; font-size:22px; color:white; padding:12px 20px 12px 0; border-right:1px solid rgba(201,168,76,.3); margin-right:4px; letter-spacing:.05em; }}
  .nav-logo span {{ color:var(--gold); }}
  .nav-links {{ display:flex; list-style:none; }}
  .nav-links li a {{ display:block; font-family:'Oswald',sans-serif; font-size:12px; font-weight:500; letter-spacing:.12em; text-transform:uppercase; color:rgba(255,255,255,.75); text-decoration:none; padding:16px 14px; transition:color .2s; position:relative; cursor:pointer; }}
  .nav-links li a::after {{ content:''; position:absolute; bottom:0; left:14px; right:14px; height:2px; background:var(--gold); transform:scaleX(0); transition:transform .2s; }}
  .nav-links li a:hover {{ color:white; }}
  .nav-links li a:hover::after {{ transform:scaleX(1); }}
  .nav-links li.active a {{ color:var(--gold-light); }}
  .nav-links li.active a::after {{ transform:scaleX(1); }}
  main {{ max-width:860px; margin:0 auto; padding:36px 20px 20px; }}
  .tagrow {{ display:flex; gap:10px; align-items:center; margin-bottom:14px; }}
  .tag {{ font-family:'Oswald',sans-serif; font-size:11px; font-weight:700; letter-spacing:.18em; text-transform:uppercase; color:var(--crimson); }}
  .status {{ font-family:'Oswald',sans-serif; font-size:10px; letter-spacing:.15em; text-transform:uppercase; color:#fff; background:var(--navy-mid); padding:3px 8px; }}
  h1 {{ font-family:'Playfair Display',serif; font-weight:900; font-size:42px; line-height:1.12; color:var(--navy); margin-bottom:14px; }}
  .deck {{ font-size:20px; line-height:1.5; color:#37415a; margin-bottom:20px; }}
  .byline {{ font-family:'Oswald',sans-serif; font-size:12px; letter-spacing:.08em; text-transform:uppercase; color:var(--muted); border-top:1px solid #ddd5c0; border-bottom:1px solid #ddd5c0; padding:10px 0; margin-bottom:24px; }}
  .byline strong {{ color:var(--navy); }}
  .heroimg {{ width:100%; display:block; border-bottom:4px solid var(--gold); margin-bottom:8px; }}
  .imgnote {{ font-family:'Oswald',sans-serif; font-size:10px; letter-spacing:.1em; text-transform:uppercase; color:var(--muted); margin-bottom:26px; }}
  .body p {{ font-size:18.5px; line-height:1.78; margin-bottom:20px; }}
  .nsbox {{ background:var(--navy); color:#fff; padding:20px 22px; margin:30px 0; }}
  .nsbox .lbl {{ font-family:'Oswald',sans-serif; font-size:11px; font-weight:700; letter-spacing:.2em; text-transform:uppercase; color:var(--gold-light); }}
  .nsbox .score {{ font-family:'Playfair Display',serif; font-weight:900; font-size:40px; line-height:1.1; }}
  .nsbox .score sup {{ font-size:16px; color:rgba(255,255,255,.6); }}
  .bar-row {{ display:flex; align-items:center; gap:10px; margin-top:8px; font-family:'Oswald',sans-serif; font-size:10px; letter-spacing:.12em; text-transform:uppercase; }}
  .bar-row .bl {{ width:74px; color:rgba(255,255,255,.75); }}
  .bar-track {{ flex:1; height:5px; background:rgba(255,255,255,.15); }}
  .bar-fill {{ height:100%; background:var(--gold); }}
  .bar-row .bv {{ width:26px; text-align:right; color:var(--gold-light); }}
  .sourcebox {{ border:1px solid #ddd5c0; border-left:4px solid var(--gold); padding:14px 18px; margin:26px 0 8px; font-size:15px; }}
  .sourcebox a {{ color:var(--crimson); font-weight:600; text-decoration:none; }}
  footer {{ max-width:860px; margin:0 auto; padding:18px 20px 40px; font-family:'Oswald',sans-serif; font-size:11px; letter-spacing:.1em; text-transform:uppercase; color:var(--muted); display:flex; justify-content:space-between; gap:12px; flex-wrap:wrap; }}
  footer a {{ color:var(--navy); text-decoration:none; }}
  @media (max-width:640px) {{ h1 {{ font-size:31px; }} .deck {{ font-size:17px; }} }}
</style>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-6YXHNK9RK1"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-6YXHNK9RK1');
</script>
</head>
<body>
<header class="topbar"><div class="topbar-in">
  <img src="../assets/logo-ns-fluid.png" alt="NS-Fluid logo">
  <div class="brand">NS<span>-</span>Fluid</div>
  <a class="back" href="../index.html">&larr; Home Page</a>
</div></header>
<nav>
  <div class="nav-inner">
    <div style="display:flex;align-items:center;">
      <div class="nav-logo">NS<span>.</span></div>
      <ul class="nav-links" id="navLinks">
        <li class="active" data-section="all"><a href="../index.html">Home</a></li>
        <li data-section="us-news"><a href="../index.html#us-news">U.S. News</a></li>
        <li data-section="world"><a href="../index.html#world">World</a></li>
        <li data-section="politics"><a href="../index.html#politics">Politics</a></li>
        <li data-section="economy"><a href="../index.html#economy">Economy</a></li>
        <li data-section="science"><a href="../index.html#science">Science</a></li>
        <li data-section="technology"><a href="../index.html#technology">Technology</a></li>
        <li data-section="opinion"><a href="../index.html#opinion">Opinion</a></li>
        <li data-section="watch"><a href="../index.html#watch">Watch</a></li>
      </ul>
    </div>
  </div>
</nav>
<main>
  <div class="tagrow"><span class="tag">{category}</span><span class="status">{status}</span></div>
  <h1>{headline}</h1>
  <div class="deck">{deck}</div>
  <div class="byline">By <strong>{author}</strong> &nbsp;|&nbsp; {bureau} &nbsp;|&nbsp; {date}</div>
  <img class="heroimg" src="../{image}" alt="{headline}">
  <div class="imgnote">Illustration &middot; NS-Fluid</div>
  <div class="body">
{paragraphs}
  </div>
  <div class="nsbox">
    <div class="lbl">NS Index &mdash; Story Score</div>
    <div class="score">{total}<sup>/100</sup></div>
{bars}
  </div>
  <div class="sourcebox">Source: {source_name}. <a href="{source_url}" target="_blank" rel="noopener">Read the original &nearr;</a><br>
  <span style="color:var(--muted); font-size:13.5px;">Summarized by NS-Fluid from the source article. Verified at the source, labeled in the open.</span></div>
</main>
<footer>
  <span>&copy; 2026 NS-Fluid</span>
  <a href="../index.html">ns-fluid.com</a>
</footer>
</body>
</html>
"""

from datetime import datetime
def fmt_date(ts):
    d = datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ")
    return d.strftime("%B %-d, %Y")

def bars(idx):
    out = []
    for k in ["impact","reach","velocity","resonance","urgency"]:
        out.append(f'    <div class="bar-row"><div class="bl">{k}</div><div class="bar-track"><div class="bar-fill" style="width:{idx[k]}%"></div></div><div class="bv">{idx[k]}</div></div>')
    return "\n".join(out)

# 1) stories.json
old = json.load(open(os.path.join(ROOT, "stories.json")))
public = []
for s in STORIES:
    p = {k: s[k] for k in ["id","headline","deck","category","section","author","bureau","timestamp","status","ns_index","views","position","image_color","image"]}
    public.append(p)
new = {"breaking_ticker": TICKER, "stories": public, "videos": old.get("videos", [])}
json.dump(new, open(os.path.join(ROOT, "stories.json"), "w"), indent=2, ensure_ascii=False)
print("stories.json written:", len(public), "stories")

# 2) article pages
os.makedirs(os.path.join(ROOT, "story"), exist_ok=True)
for s in STORIES:
    page = PAGE.format(
        headline=esc(s["headline"]), deck=esc(s["deck"]), category=esc(s["category"]),
        status=esc(s["status"]), author=esc(s["author"]), bureau=esc(s["bureau"]),
        date=fmt_date(s["timestamp"]), image=s["image"],
        paragraphs="\n".join(f"    <p>{esc(p)}</p>" for p in s["body"]),
        total=s["ns_index"]["total"], bars=bars(s["ns_index"]),
        source_name=esc(s["source_name"]), source_url=s["source_url"])
    open(os.path.join(ROOT, "story", s["id"] + ".html"), "w").write(page)
print("article pages written:", len(STORIES))

# 3) index.html wiring
idx_path = os.path.join(ROOT, "index.html")
src = open(idx_path).read()

helper = """
// ─── STORY ART ────────────────────────────────────────────
function artStyle(s) {
  return s.image ? `background-image:url('${s.image}');background-size:cover;background-position:center;` : `background:${s.image_color};`;
}
"""
anchor = "// ─── RENDER HOME"
assert anchor in src
src = src.replace(anchor, helper.strip() + "\n\n" + anchor, 1)

n = src.count('style="background:${s.image_color};"')
src = src.replace('style="background:${s.image_color};"', 'style="${artStyle(s)}"')
print("card art replacements:", n)

# hero art + conditional capitol svg
src = src.replace('style="background:${hero.image_color};"', 'style="${artStyle(hero)}"', 1)
m = re.search(r'<svg style="position:absolute;bottom:0;left:50%.*?</svg>', src, re.S)
assert m, "hero svg not found"
svg = m.group(0)
src = src.replace(svg, "${hero.image ? '' : `" + svg + "`}", 1)
print("hero svg made conditional")

# openStory -> real navigation
m = re.search(r'function openStory\(id\) \{.*?\n\}', src, re.S)
assert m, "openStory not found"
src = src.replace(m.group(0), "function openStory(id) {\n  window.location.href = 'story/' + id + '.html';\n}", 1)
print("openStory rewired")

# fallback data -> mirror the new edition
fb_stories = json.dumps(public, ensure_ascii=False)
src, n_t = re.subn(r'const FALLBACK_TICKER = \[.*?\];', 'const FALLBACK_TICKER = ' + json.dumps(TICKER, ensure_ascii=False) + ';', src, count=1, flags=re.S)
assert n_t == 1, "FALLBACK_TICKER pattern did not match — fallback NOT refreshed"
src, n_s = re.subn(r'const FALLBACK_STORIES = \[.*?\];', 'const FALLBACK_STORIES = ' + fb_stories + ';', src, count=1, flags=re.S)
assert n_s == 1, "FALLBACK_STORIES pattern did not match — fallback NOT refreshed"
print("fallback data refreshed")
open(idx_path, "w").write(src)

# 4) sitemap
sm_path = os.path.join(ROOT, "sitemap.xml")
sm = open(sm_path).read()
adds = "".join(f"  <url>\n    <loc>https://ns-fluid.com/story/{s['id']}.html</loc>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n" for s in STORIES)
assert "</urlset>" in sm
sm = sm.replace("</urlset>", adds + "</urlset>", 1)
open(sm_path, "w").write(sm)
print("sitemap updated")
print("BUILD OK")
