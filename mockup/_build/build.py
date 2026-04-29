"""Build all HTML pages for the Greg Allen site mockup.

Lives at:        mockup/_build/build.py
Writes pages to: mockup/ (one level up)
Run with:        python3 mockup/_build/build.py
"""
import os, html

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)  # mockup/, where pages get written


def head(title, prefix):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="Gregory C. Allen — independent advisor and scholar on AI policy, US–China competition, and export controls. Formerly Senior Adviser at the Wadhwani AI Center, CSIS, and Director of Strategy &amp; Policy at the DoD JAIC.">
<meta property="og:title" content="{title}">
<meta property="og:type" content="website">
<meta property="og:image" content="{prefix}assets/images/portrait.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600&family=IBM+Plex+Serif:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/css/styles.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
"""


def header(prefix, current=""):
    # nav_items: (href, label, kind)
    # kind: '' = plain text link, 'cta' = outlined button, 'cta-primary' = filled button
    # 'external' = absolute URL, opens in new tab
    nav_items = [
        ("index.html",               "Biography",    "",            False),
        ("publications/index.html",  "Publications", "",            False),
        ("press.html",               "Press",        "",            False),
        ("photos.html",              "Photos",       "",            False),
        ("contact.html",             "Contact",      "",            False),
        ("podcast.html",             "Podcast",      "cta-primary", False),
        # Newsletter links externally to Substack — replace URL when set up
        ("https://decisiontreeresearch.substack.com",
                                     "Newsletter ↗", "cta-primary", True),
    ]
    nav_lines = []
    for href, name, kind, external in nav_items:
        classes = []
        if kind: classes.append("nav-" + kind)
        if not external and current and current == name.lower():
            classes.append("active")
        cls = (' class="' + " ".join(classes) + '"') if classes else ""
        link = href if external else (prefix + href)
        attrs = ' target="_blank" rel="noopener"' if external else ""
        nav_lines.append(f'  <a href="{link}"{cls}{attrs}>{name}</a>')
    nav_html = "\n".join(nav_lines)
    return f"""<header class="site-header">
<div class="container site-header-inner">
  <a class="site-logo" href="{prefix}index.html">Gregory C. Allen</a>
  <nav class="site-nav" aria-label="Primary">
{nav_html}
  </nav>
  <button class="mobile-toggle" aria-label="Toggle navigation" aria-expanded="false"><span></span></button>
</div>
</header>
<main id="main">
"""



def footer(prefix):
    return f"""</main>
<footer class="site-footer">
<div class="container">
  <div class="footer-top">
    <ul class="footer-nav" aria-label="Site navigation">
      <li><a href="{prefix}index.html">Biography</a></li>
      <li><a href="{prefix}publications/index.html">Publications</a></li>
      <li><a href="{prefix}podcast.html">Podcast</a></li>
      <li><a href="{prefix}press.html">Press</a></li>
      <li><a href="{prefix}photos.html">Photos</a></li>
      <li><a href="{prefix}contact.html">Contact</a></li>
    </ul>
    <ul class="footer-social" aria-label="Social">
      <li><a href="https://x.com/Gregory_C_Allen" target="_blank" rel="noopener">X / @Gregory_C_Allen</a></li>
      <li><a href="https://www.linkedin.com/in/gregallen2" target="_blank" rel="noopener">LinkedIn</a></li>
    </ul>
  </div>
  <div class="footer-bottom">
    <span>© 2026 Gregory C. Allen · <span class="muted">Last updated April 2026</span></span>
  </div>
</div>
</footer>
<script src="{prefix}assets/js/data.js"></script>
<script src="{prefix}assets/js/main.js"></script>
</body>
</html>
"""


def page(title, body_content, prefix, current=""):
    return head(title, prefix) + header(prefix, current) + body_content + footer(prefix)


# ============================================================
# Page contents
# ============================================================

def home(prefix):
    return f"""
<section class="hero">
<div class="container">
  <div class="hero-grid">
    <div>
      <h1 style="font-size: clamp(1.6rem, 2.6vw, 2rem); margin-bottom: 1.25rem;">Bio</h1>
      <div class="bio-prose">
        <p>Gregory C. Allen is the founder and CEO of Decision Tree Research, an independent research and analysis company focused on the intersection of national security, economic resilience, and strategic technologies. For more than a decade, Allen has authored some of the most impactful research and advised the most influential global leaders across the AI, semiconductors, space, and defense industries.</p>
        <p>Previously, Allen spent four years at the Center for Strategic and International Studies (CSIS), where he led a team of scholars researching AI policy, governance, diplomacy, geopolitics, and national security.</p>
        <p>Prior to CSIS, he was Director of Strategy and Policy at the Department of Defense Joint Artificial Intelligence Center, where he oversaw development and implementation of the DoD's AI strategy. Earlier in his career, he was head of market analysis and competitive strategy at Blue Origin.</p>
        <p>Allen holds a joint MPP/MBA from the Harvard Kennedy School of Government and the Harvard Business School.</p>
      </div>
    </div>
    <div class="hero-portrait-frame">
      <div class="hero-portrait" style="background-image: url('{prefix}assets/images/portrait.jpg');" role="img" aria-label="Portrait of Gregory C. Allen"></div>
    </div>
  </div>
</div>
</section>

<section class="logo-wall section-tight">
<div class="container">
  <span class="eyebrow eyebrow-muted">Research featured in</span>
  <div class="logo-wall-grid" data-logo-wall></div>
</div>
</section>

<section class="quote-band">
<div class="container">
  <div class="quote-grid">
    <div>
      <blockquote class="pull">&ldquo;Very much at the center of the formulation of current U.S. policy.&rdquo;</blockquote>
      <div class="quote-cite">— The Economist</div>
    </div>
    <div>
      <blockquote class="pull">&ldquo;The most-watched U.S. analyst on the subject.&rdquo;</blockquote>
      <div class="quote-cite">— Semafor</div>
    </div>
  </div>
</div>
</section>

<section class="section-bg-light">
<div class="container">
  <div class="section-head">
    <h2>Explore by topic</h2>
    <a href="{prefix}publications/index.html">All topics →</a>
  </div>
  <div class="topic-grid">
    <a class="topic-tile t-us-china" href="{prefix}publications/topics/us-china.html" data-topic-tile="us-china">
      <div class="topic-tile-title">US–China AI competition</div>
      <div class="topic-tile-count">·</div>
    </a>
    <a class="topic-tile t-export" href="{prefix}publications/topics/export-controls.html" data-topic-tile="export-controls">
      <div class="topic-tile-title">Export controls</div>
      <div class="topic-tile-count">·</div>
    </a>
    <a class="topic-tile t-defense" href="{prefix}publications/topics/defense-ai.html" data-topic-tile="defense-ai">
      <div class="topic-tile-title">Defense AI</div>
      <div class="topic-tile-count">·</div>
    </a>
    <a class="topic-tile t-diplomacy" href="{prefix}publications/topics/ai-diplomacy.html" data-topic-tile="ai-diplomacy">
      <div class="topic-tile-title">AI diplomacy</div>
      <div class="topic-tile-count">·</div>
    </a>
    <a class="topic-tile t-policy" href="{prefix}publications/topics/policy-safety-governance.html" data-topic-tile="policy-safety-governance">
      <div class="topic-tile-title">AI Policy, Safety, and Governance</div>
      <div class="topic-tile-count">·</div>
    </a>
  </div>
</div>
</section>

"""


def writing_archive(prefix):
    return f"""
<section class="page-hero section-bg-light">
<div class="container">
  <span class="eyebrow">Publications</span>
  <h1>Reports, op-eds, testimony, commentary, and translations.</h1>
  <p class="lede">A filterable archive of published work. Filter by type or topic, or search inline. Reverse-chronological within each filter.</p>
</div>
</section>

<section class="section-tight" style="padding-bottom: 0;">
<div class="container">
  <h2>Selected work</h2>
  <p class="lede">A curated set of reports and analysis flagged as the most consequential. The full archive is below.</p>
  <div class="cover-card-grid" data-selected-work></div>
</div>
</section>

<section data-writing-archive>
<div class="container">

<div class="section-head" style="margin-top: 2rem;">
  <h2>Full archive</h2>
  <span class="muted small"><span data-writing-count></span></span>
</div>

<div class="filter-bar" style="position: sticky;">
  <div class="container" style="padding: 0;">
    <div class="filter-row">
      <span class="filter-label">Type</span>
      <button class="chip active" data-w-type="all">All</button>
      <button class="chip" data-w-type="report">Reports</button>
      <button class="chip" data-w-type="op-ed">Op-eds</button>
      <button class="chip" data-w-type="commentary">Commentary</button>
      <button class="chip" data-w-type="critical-questions">Critical questions</button>
      <button class="chip" data-w-type="testimony">Congressional Testimony</button>
      <button class="chip" data-w-type="translation">Translations</button>
    </div>
    <div class="filter-row">
      <span class="filter-label">Topic</span>
      <button class="chip active" data-w-topic="all">All</button>
      <button class="chip" data-w-topic="us-china">US–China</button>
      <button class="chip" data-w-topic="export-controls">Export controls</button>
      <button class="chip" data-w-topic="defense-ai">Defense AI</button>
      <button class="chip" data-w-topic="ai-diplomacy">AI diplomacy</button>
      <button class="chip" data-w-topic="policy-safety-governance">Policy, safety &amp; governance</button>
    </div>
    <div class="filter-row">
      <input class="search-input" type="search" placeholder="Search titles…" data-search>
    </div>
  </div>
</div>

<div class="cards-3" data-writing-list></div>

</div>
</section>

"""


def writing_item_sample(prefix):
    return f"""
<article>
<header class="article-header">
<div class="container container-prose">
  <span class="eyebrow">Report · CSIS</span>
  <h1>Choking Off China's Access to the Future of AI</h1>
  <div class="article-meta">
    <span><strong>October 11, 2022</strong></span>
    <span>Center for Strategic and International Studies</span>
    <span><a href="https://www.csis.org/analysis/choking-chinas-access-future-ai" target="_blank" rel="noopener">Read at CSIS</a></span>
  </div>
</div>
</header>

<div class="container container-prose">
  <div class="article-body">
    <p>A CSIS report published October 2022, in the immediate aftermath of the U.S. Department of Commerce's October 7 expansion of export controls on advanced semiconductors and semiconductor manufacturing equipment to China.</p>

    <div class="article-aside">
      <h3>Read the report</h3>
      <p>The full report is hosted at CSIS, where it remains under CSIS copyright. <a href="https://www.csis.org/analysis/choking-chinas-access-future-ai" target="_blank" rel="noopener">Read the full text at CSIS</a>.</p>
    </div>

    <h2>About this page</h2>
    <p>This is an example of how individual signature publications get a hosted landing page on this site — a canonical Greg-controlled URL with the metadata, a short framing, and a link to the canonical full text at the publisher.</p>
    <p>For most publications in the archive, cards link directly to the publisher's URL without a hosted landing page. Only signature pieces get this treatment, and only for SEO and citation reasons — not to reproduce content the publisher owns.</p>

    <h2>Related</h2>
    <ul>
      <li><a href="{prefix}publications/topics/export-controls.html">More on export controls</a></li>
      <li><a href="{prefix}publications/topics/us-china.html">More on US–China AI competition</a></li>
      <li><a href="{prefix}publications/index.html">Browse the full archive</a></li>
    </ul>
  </div>
</div>
</article>
"""


# Topic page generator
def topic_page(slug, name, intro_paragraphs, prefix):
    paragraphs = "\n    ".join(f"<p>{p}</p>" for p in intro_paragraphs)
    return f"""
<section class="topic-hero">
<div class="container">
  <span class="eyebrow">Topic</span>
  <h1>{name}</h1>
  <div class="topic-intro">
    {paragraphs}
  </div>
</div>
</section>

<section class="topic-essential">
<div class="container">
  <h2>Essential reading</h2>
  <p class="lede">Selected pieces of mine on this topic, drawn from the full archive.</p>
  <div class="cards-3" data-topic-essential="{slug}"></div>
  <p style="margin-top: 1.5rem;"><a href="{prefix}publications/index.html">Browse the full archive →</a></p>
</div>
</section>

<section class="topic-coverage-band">
<div class="container">
  <h3>Commentary on this topic has appeared in</h3>
  <div class="logo-wall-grid" data-topic-coverage="{slug}"></div>
</div>
</section>

<section>
<div class="container container-narrow" style="text-align: center;">
  <h2>Want to dig deeper?</h2>
  <p class="lede">Gregory C. Allen speaks and advises on this topic regularly.</p>
  <div style="display: inline-flex; gap: 0.6rem; flex-wrap: wrap; justify-content: center;">
    <a class="btn btn-primary" href="{prefix}contact.html#speaking">Speaking inquiry</a>
    <a class="btn btn-outline" href="{prefix}contact.html#advisory">Advisory inquiry</a>
  </div>
</div>
</section>
"""


def topic_us_china(prefix):
    return topic_page("us-china", "US–China AI competition", [
        "Strategic competition between the United States and China over artificial intelligence is the defining technology-policy story of this decade. The supply chains, talent flows, military applications, and diplomatic architecture around it are all in motion.",
        "Allen has written and testified on this topic since 2022, including before the U.S.–China Economic and Security Review Commission, and hosts a podcast that frequently digs into developments inside both countries' AI ecosystems."
    ], prefix)


def topic_export_controls(prefix):
    return topic_page("export-controls", "Export controls", [
        "U.S. and allied controls on advanced semiconductors, semiconductor manufacturing equipment, and AI model weights are the most consequential technology-policy lever of the last decade. They are also among the most contested.",
        "Allen's work covers the design, evasion, enforcement, and unintended consequences of these controls — including testimony to Congress on multilateral export-control regimes, and ongoing analysis as the policy framework evolves under successive administrations."
    ], prefix)


def topic_policy_safety_governance(prefix):
    return topic_page("policy-safety-governance", "AI Policy, Safety, and Governance", [
        "U.S. and international action on artificial intelligence — executive orders, congressional action, agency rule-making, and the broader question of who governs AI in America and abroad.",
        "Frontier AI risks, safety research, model evaluations, and the international governance architecture around them — from the Bletchley Declaration through the International AI Safety Report series. Allen's commentary on this beat appears regularly in The New York Times, Bloomberg, the Financial Times, the Washington Post, NPR, the Economist, Politico, and other outlets."
    ], prefix)


def topic_defense_ai(prefix):
    return topic_page("defense-ai", "Defense AI", [
        "Artificial intelligence inside the Department of Defense — autonomy, software-defined warfare, JAIC and CDAO, contracting, and the policy choices that shape military AI adoption.",
        "Allen served as Director of Strategy and Policy at the DoD Joint Artificial Intelligence Center, where he oversaw the development and implementation of the DoD's AI strategy. His current writing on defense AI builds on that direct operational experience."
    ], prefix)


def topic_ai_diplomacy(prefix):
    return topic_page("ai-diplomacy", "AI diplomacy", [
        "Bilateral and multilateral diplomacy around artificial intelligence — the G7, the AI Safety Summit series, the India AI Impact Summit, and the role of allies and partners in shaping AI norms.",
        "Allen has participated in shaping the U.S. and allied AI policy agenda at major international fora including the 2023 and 2024 G7 Summits and the AI Safety Summit series."
    ], prefix)


def podcast(prefix):
    return f"""
<section class="podcast-hero">
<div class="container">
  <div class="podcast-hero-grid">
    <div class="podcast-hero-text">
      <span class="eyebrow">Podcast · Launching May 2026</span>
      <h1>The AI Power Podcast</h1>
      <p class="podcast-positioning">Conversations with the people shaping artificial intelligence and the global power competition built around it &mdash; policymakers, builders, executives, and analysts at the intersection of AI, geopolitics, and economic security.</p>
      <p class="podcast-positioning-detail">Hosted by Gregory C. Allen. A new show from Decision Tree Research.</p>

      <div class="podcast-subscribe-buttons">
        <a class="podcast-subscribe-btn" href="#" target="_blank" rel="noopener">
          <span class="subscribe-platform">Apple Podcasts</span>
          <span class="subscribe-status">Subscribe when live</span>
        </a>
        <a class="podcast-subscribe-btn" href="#" target="_blank" rel="noopener">
          <span class="subscribe-platform">Spotify</span>
          <span class="subscribe-status">Subscribe when live</span>
        </a>
        <a class="podcast-subscribe-btn" href="#" target="_blank" rel="noopener">
          <span class="subscribe-platform">YouTube</span>
          <span class="subscribe-status">Subscribe when live</span>
        </a>
        <a class="podcast-subscribe-btn" href="#" target="_blank" rel="noopener">
          <span class="subscribe-platform">RSS</span>
          <span class="subscribe-status">Feed when live</span>
        </a>
      </div>

      <form class="podcast-notify-form" data-newsletter>
        <label for="podcast-email" class="podcast-notify-label">Or get an email when episode one drops:</label>
        <div class="podcast-notify-inline">
          <input id="podcast-email" type="email" class="newsletter-input" placeholder="your@email.com" aria-label="Email" required>
          <button type="submit" class="btn btn-primary">Notify me</button>
        </div>
      </form>
    </div>
    <div class="podcast-hero-art">
      <img src="{prefix}assets/images/podcast-power.png" alt="The AI Power Podcast cover art">
    </div>
  </div>
</div>
</section>

<section>
<div class="container">
  <div class="podcast-lineage">
    <span class="eyebrow">Built on 100+ episodes</span>
    <h2>From The AI Policy Podcast to The AI Power Podcast</h2>
    <p class="lede">From January 2024 to April 2026, Gregory C. Allen hosted <em>The AI Policy Podcast</em> at CSIS &mdash; more than one hundred episodes featuring policy principals, researchers, executives, and journalists working at the intersection of AI and national security.</p>
  </div>

  <div class="podcast-succession-compact">
    <div class="podcast-card-compact">
      <img src="{prefix}assets/images/podcast-policy.jpg" alt="AI Policy Podcast cover art">
      <div class="podcast-card-name">AI Policy Podcast</div>
      <div class="podcast-card-dates">2024 &ndash; 2026 · CSIS</div>
    </div>
    <div class="podcast-arrow-compact" aria-hidden="true">→</div>
    <div class="podcast-card-compact">
      <img src="{prefix}assets/images/podcast-power.png" alt="AI Power Podcast cover art">
      <div class="podcast-card-name">AI Power Podcast</div>
      <div class="podcast-card-dates">2026 &ndash; present · Decision Tree Research</div>
    </div>
  </div>

  <div class="podcast-interviews">
    <h3>Prior interviews on The AI Policy Podcast</h3>
    <p class="lede" style="text-align: center; max-width: 640px; margin: 0 auto 2.5rem;">A representative selection of conversations from the 100+ episodes hosted at CSIS, grouped by speaker. Each entry links directly to the episode at CSIS.</p>

    <h4 class="interview-group-heading">Government and senior officials</h4>
    <ul class="interview-list">
      <li>
        <div class="interview-name">Hon. Michael Bennet &amp; Hon. Todd Young</div>
        <div class="interview-role">United States Senators (Colorado, Indiana)</div>
        <p class="interview-desc">A bipartisan conversation on global technology competition with China.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/global-technology-competition-age-ai" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Hon. Jay Obernolte</div>
        <div class="interview-role">U.S. Representative; co-chair, House Bipartisan Task Force on AI</div>
        <p class="interview-desc">The future of U.S. AI regulation, federal preemption, and prospects for congressional action.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/congressman-jay-obernolte-future-us-ai-regulation" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Dr. Alondra Nelson</div>
        <div class="interview-role">Harold F. Linder Chair, Institute for Advanced Study; former Acting Director, White House OSTP</div>
        <p class="interview-desc">The Blueprint for an AI Bill of Rights and the broader AI policy landscape.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/understanding-ai-policy-landscape-alondra-nelson" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Hon. Michael Kratsios</div>
        <div class="interview-role">Director, White House Office of Science and Technology Policy</div>
        <p class="interview-desc">The Trump administration's AI Action Plan and U.S. AI leadership amid strategic competition with China.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/unpacking-white-house-ai-action-plan-ostp-director-michael-kratsios" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Dr. Ben Buchanan</div>
        <div class="interview-role">Special Advisor for AI, The White House</div>
        <p class="interview-desc">U.S. priorities for domestic and international AI governance.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/us-priorities-domestic-and-international-ai-governance-ben-buchanan" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Elizabeth Kelly</div>
        <div class="interview-role">Director, U.S. AI Safety Institute, NIST</div>
        <p class="interview-desc">The U.S. AISI's strategic vision, the AI Executive Order, and the international AI safety institute network.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/us-vision-ai-safety-conversation-elizabeth-kelly-director-us-ai-safety" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Dr. Radha Plumb</div>
        <div class="interview-role">Chief Digital and AI Officer, U.S. Department of Defense</div>
        <p class="interview-desc">The CDAO's role in transforming the Department's AI adoption.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/ai-transformation-dod-conversation-chief-digital-and-ai-officer-dr-radha" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Schuyler Moore, Justin Fanelli &amp; Dr. Alex Miller</div>
        <div class="interview-role">Chief Technology Officers of U.S. Central Command, the Department of the Navy, and the Chief of Staff of the Army</div>
        <p class="interview-desc">The warfighter's adoption of emerging technologies across combatant commands and services.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/ai-and-advanced-technologies-fight-combatant-command-and-service" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Hon. Andrei Iancu</div>
        <div class="interview-role">Former Director, U.S. Patent and Trademark Office; former Undersecretary of Commerce for Intellectual Property</div>
        <p class="interview-desc">AI and intellectual property — copyright, patent subject-matter eligibility, and inventorship.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/understanding-what-intellectual-property-regulation-means-ai-andrei" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
    </ul>

    <h4 class="interview-group-heading">International leaders and diplomats</h4>
    <ul class="interview-list">
      <li>
        <div class="interview-name">H.E. Amb. Vinay Kwatra &amp; H.E. Amb. Laurent Bili</div>
        <div class="interview-role">Ambassadors of India and France to the United States</div>
        <p class="interview-desc">Bilateral diplomacy and the multilateral architecture around global AI summits.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/indian-and-french-ambassadors-us-global-ai-summits" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">S. Krishnan</div>
        <div class="interview-role">Secretary, Ministry of Electronics and Information Technology, Government of India</div>
        <p class="interview-desc">India's AI strategy and the lead-up to the India AI Impact Summit.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/previewing-indias-ai-impact-summit-meity-secretary-s-krishnan" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Marietje Schaake</div>
        <div class="interview-role">Former Member of the European Parliament; International Policy Fellow, Stanford</div>
        <p class="interview-desc">The drafting, compliance, and systemic-risk provisions of the EU AI Act Code of Practice.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/unpacking-eu-ai-act-code-practice-marietje-schaake" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Dragoș Tudorache</div>
        <div class="interview-role">Former Member of the European Parliament; co-rapporteur, EU AI Act</div>
        <p class="interview-desc">The EU AI Act roadmap, the AI Office, and balancing innovation with regulation.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/european-perspective-ai-governance-dragos-tudorache" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
    </ul>

    <h4 class="interview-group-heading">Industry executives and founders</h4>
    <ul class="interview-list">
      <li>
        <div class="interview-name">Alexandr Wang</div>
        <div class="interview-role">Founder and Chief Executive Officer, Scale AI</div>
        <p class="interview-desc">Securing U.S. AI leadership amid intensifying competition with China.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/scale-ais-alexandr-wang-securing-us-ai-leadership" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Jennifer Pahlka</div>
        <div class="interview-role">Founder, Code for America; author, <em>Recoding America</em></div>
        <p class="interview-desc">Reforming government for the AI era.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/jennifer-pahlka-reforming-government-ai-era" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Ryan Tseng</div>
        <div class="interview-role">Co-founder and Chief Executive Officer, Shield AI</div>
        <p class="interview-desc">Building an autonomous future for the U.S. Department of Defense.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/shield-ais-ryan-tseng-building-autonomous-future-dod" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Jim Rowan</div>
        <div class="interview-role">Chief Executive Officer, Volvo Cars</div>
        <p class="interview-desc">AI and autonomy in the automotive industry, fragmented driving regulation, and U.S.&ndash;China commercial tensions.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/future-ai-and-autonomy-automotive-industry-volvo-ceo-jim-rowan" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Vilas Dhar</div>
        <div class="interview-role">President and Trustee, Patrick J. McGovern Foundation</div>
        <p class="interview-desc">The promise of AI governance and equitable, sustainable AI futures.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/promise-ai-governance-vilas-dhar" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Owen Larter</div>
        <div class="interview-role">Head of Frontier Policy and Public Affairs, Google DeepMind</div>
        <p class="interview-desc">The under-appreciated role of AI standards in shaping how AI is developed and governed.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/crash-course-ai-standards-google-deepminds-owen-larter" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Jai Ramaswamy &amp; Matt Perault</div>
        <div class="interview-role">Andreessen Horowitz</div>
        <p class="interview-desc">a16z's AI policy agenda, defense-tech investments, and federal versus state regulation.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/andreessen-horowitzs-jai-ramaswamy-matt-perault-ai-regulation-innovation" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
    </ul>

    <h4 class="interview-group-heading">Authors and academics</h4>
    <ul class="interview-list">
      <li>
        <div class="interview-name">Prof. Chris Miller</div>
        <div class="interview-role">Professor of International History, Tufts University; author, <em>Chip War</em></div>
        <p class="interview-desc">The state of the global semiconductor competition.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/state-global-semiconductor-competition-chris-miller" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Katrina Manson</div>
        <div class="interview-role">Author, <em>Project Maven: A Marine Colonel, His Team, and the Dawn of AI Warfare</em></div>
        <p class="interview-desc">Inside Project Maven and the dawn of AI-powered warfare.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/inside-project-maven-and-ai-powered-warfare-katrina-manson" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Prof. Harry Holzer</div>
        <div class="interview-role">Professor, Georgetown University; former Chief Economist, U.S. Department of Labor</div>
        <p class="interview-desc">How AI is set to transform labor markets.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/impact-ai-labor-harry-holzer" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Kyle Chan</div>
        <div class="interview-role">Researcher, Princeton University; China industrial policy specialist</div>
        <p class="interview-desc">The tools, priorities, and impact of China's AI industrial policy.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/chinas-ai-industrial-policy-kyle-chan" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Matt Sheehan</div>
        <div class="interview-role">Fellow, Carnegie Endowment for International Peace</div>
        <p class="interview-desc">Mapping Chinese AI regulation.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/mapping-chinese-ai-regulation-matt-sheehan" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
    </ul>

    <h4 class="interview-group-heading">AI policy experts and analysts</h4>
    <ul class="interview-list">
      <li>
        <div class="interview-name">Andrew Freedman</div>
        <div class="interview-role">Chief Strategy Officer, Fathom</div>
        <p class="interview-desc">A new vision for advancing AI governance.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/new-vision-advancing-ai-governance-andrew-freedman" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Dean Ball</div>
        <div class="interview-role">Research Fellow, Mercatus Center, George Mason University</div>
        <p class="interview-desc">The state and local AI regulation landscape.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/state-and-local-ai-regulation-landscape-dean-ball" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Stephen Clare &amp; Stephen Casper</div>
        <div class="interview-role">Writers, International AI Safety Report</div>
        <p class="interview-desc">Findings on technical safeguards and policy implications of the second International AI Safety Report.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/inside-second-international-ai-safety-report-writers-stephen-clare-and" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Miles Brundage &amp; Chris Rohlf</div>
        <div class="interview-role">Independent AI security researchers</div>
        <p class="interview-desc">AI cybersecurity, securing model weights, and the offense&ndash;defense balance.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/ai-cybersecurity-and-securing-model-weights-miles-brundage-and-chris" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Lennart Heim</div>
        <div class="interview-role">Senior Information Scientist, RAND Corporation</div>
        <p class="interview-desc">Week one of the Trump administration's AI policy, AGI timelines, and DeepSeek.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/week-1-trump-administration-agi-timelines-and-deepseek" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Dr. Jeff Alstott</div>
        <div class="interview-role">National Science Foundation; Director, Center for Technology and Security Policy, RAND Corporation</div>
        <p class="interview-desc">The past, present, and future of technology forecasting and the NSF's APTO initiative.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/past-present-and-future-technology-forecasting-jeff-alstott" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Kateryna Bondar</div>
        <div class="interview-role">Fellow, Wadhwani AI Center, CSIS</div>
        <p class="interview-desc">Russia's military AI, sovereign drone ecosystems, and AI-enabled command and control.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/unpacking-russian-military-ai-kateryna-bondar" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Chris McGuire</div>
        <div class="interview-role">AI and semiconductor export-controls expert</div>
        <p class="interview-desc">China's EUV Manhattan Project and export-control mythbusting.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/chinas-euv-manhattan-project-and-export-control-mythbusting-chris" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Georgia Adamson &amp; Saif Khan</div>
        <div class="interview-role">Institute for Progress</div>
        <p class="interview-desc">Whether the United States should sell Nvidia's Blackwell B30A chips to China.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/what-sales-nvidias-blackwell-chip-china-would-mean-ai-race" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
      <li>
        <div class="interview-name">Joseph Majkut</div>
        <div class="interview-role">Director, Energy Security and Climate Change Program, CSIS</div>
        <p class="interview-desc">The energy cost of AI.</p>
        <a class="interview-link" href="https://www.csis.org/podcasts/ai-policy-podcast/energy-cost-ai-joseph-majkut" target="_blank" rel="noopener">Listen to the episode →</a>
      </li>
    </ul>

    <p class="muted small" style="text-align: center; margin-top: 1.5rem;">A representative selection &mdash; the full archive spans 100+ episodes.</p>
  </div>
</div>
</section>

<section class="section-bg-dark podcast-archive">
<div class="container">
  <span class="eyebrow">Catch up on 100+ episodes</span>
  <h2>The AI Policy Podcast archive</h2>
  <p class="podcast-archive-lede">The full back catalog of <em>The AI Policy Podcast</em> remains available at CSIS. Subscribe to the existing show wherever you listen:</p>
  <div class="podcast-archive-buttons">
    <a class="btn btn-on-dark btn-outline" href="https://podcasts.apple.com/us/podcast/the-ai-policy-podcast" target="_blank" rel="noopener">Apple Podcasts</a>
    <a class="btn btn-on-dark btn-outline" href="https://open.spotify.com/show/" target="_blank" rel="noopener">Spotify</a>
    <a class="btn btn-on-dark btn-outline" href="https://www.youtube.com/@CSIS" target="_blank" rel="noopener">YouTube</a>
    <a class="btn btn-on-dark btn-outline" href="https://www.csis.org/podcasts/ai-policy-podcast" target="_blank" rel="noopener">CSIS site</a>
  </div>
</div>
</section>
"""


def press(prefix):
    return f"""
<section class="page-hero section-bg-light">
<div class="container">
  <h1>Quoted, cited, and interviewed across <span data-stat="unique-outlets">·</span> different news outlets since 2022.</h1>
</div>
</section>

<section data-press-archive>
<div class="container">
  <div class="section-head">
    <h2>Full archive</h2>
    <span class="muted small" data-press-count></span>
  </div>

  <div class="filter-bar" style="position: sticky;">
    <div class="container" style="padding: 0;">
      <div class="filter-row">
        <span class="filter-label">Year</span>
        <button class="chip active" data-year="all">All</button>
        <button class="chip" data-year="2026">2026</button>
        <button class="chip" data-year="2025">2025</button>
        <button class="chip" data-year="2024">2024</button>
        <button class="chip" data-year="2023">2023</button>
        <button class="chip" data-year="2022">2022</button>
      </div>
      <div class="filter-row">
        <input class="search-input" type="search" placeholder="Search title or outlet…" data-search>
      </div>
    </div>
  </div>

  <ul class="archive-list" data-press-list></ul>

  <div style="text-align: center; margin-top: 2rem;">
    <button class="btn btn-outline" data-show-more>Show more</button>
  </div>
</div>
</section>
"""


def contact(prefix):
    return f"""
<section class="page-hero section-bg-light">
<div class="container">
  <span class="eyebrow">Contact</span>
  <h1>Get in touch.</h1>
  <p class="lede">Inquiries are routed by type so each one reaches Allen with the right context. Pick the closest fit below.</p>
</div>
</section>

<section>
<div class="container">

  <div class="inquiry-router" role="tablist">
    <button class="inquiry-button active" data-inquiry="media" role="tab"><h3>Media</h3><p>Quotes, interviews, background. Fast triage.</p></button>
    <button class="inquiry-button" data-inquiry="speaking" role="tab"><h3>Speaking</h3><p>Keynotes, panels, briefings, fireside chats.</p></button>
    <button class="inquiry-button" data-inquiry="advisory" role="tab"><h3>Advisory</h3><p>Briefings, retainers, expert witness, due diligence.</p></button>
    <button class="inquiry-button" data-inquiry="general" role="tab"><h3>General</h3><p>Students, researchers, collaborators, public.</p></button>
  </div>

  <!-- Media -->
  <div class="inquiry-pane active" data-pane="media">
    <div class="inquiry-sla"><strong>Response time:</strong> within 24 hours during U.S. business days. For breaking deadlines, lead with the deadline in the subject line.</div>
    <form class="form" data-validate data-success-message="Thanks — your media inquiry has been received. Replies typically come within 24 hours during U.S. business days.">
      <div class="form-row">
        <div class="form-field">
          <label for="m-name">Name<span class="req">*</span></label>
          <input id="m-name" type="text" required>
          <div class="form-error">Required.</div>
        </div>
        <div class="form-field">
          <label for="m-outlet">Outlet<span class="req">*</span></label>
          <input id="m-outlet" type="text" required>
          <div class="form-error">Required.</div>
        </div>
      </div>
      <div class="form-row">
        <div class="form-field">
          <label for="m-email">Email<span class="req">*</span></label>
          <input id="m-email" type="email" required>
          <div class="form-error">Valid email required.</div>
        </div>
        <div class="form-field">
          <label for="m-deadline">Deadline</label>
          <input id="m-deadline" type="text" placeholder="e.g., 6pm ET today">
        </div>
      </div>
      <div class="form-field">
        <label for="m-topic">Topic / story angle<span class="req">*</span></label>
        <textarea id="m-topic" required></textarea>
        <div class="form-error">Required.</div>
      </div>
      <div class="form-actions">
        <button type="submit" class="btn btn-primary btn-large">Send</button>
      </div>
    </form>
  </div>

  <!-- Speaking -->
  <div class="inquiry-pane" data-pane="speaking">
    <div class="inquiry-sla"><strong>Response time:</strong> 2–5 business days. For events more than 90 days out, please share the budget range to help triage.</div>
    <form class="form" data-validate data-success-message="Thanks — your speaking inquiry has been received. Replies typically come within 2–5 business days.">
      <div class="form-row">
        <div class="form-field">
          <label for="s-name">Name<span class="req">*</span></label>
          <input id="s-name" type="text" required>
          <div class="form-error">Required.</div>
        </div>
        <div class="form-field">
          <label for="s-org">Organization<span class="req">*</span></label>
          <input id="s-org" type="text" required>
          <div class="form-error">Required.</div>
        </div>
      </div>
      <div class="form-row">
        <div class="form-field">
          <label for="s-email">Email<span class="req">*</span></label>
          <input id="s-email" type="email" required>
          <div class="form-error">Valid email required.</div>
        </div>
        <div class="form-field">
          <label for="s-date">Event date</label>
          <input id="s-date" type="text">
        </div>
      </div>
      <div class="form-field">
        <label for="s-detail">Format, audience, location, and budget</label>
        <textarea id="s-detail" placeholder="Keynote / panel / briefing; size and profile of audience; location; budget range."></textarea>
      </div>
      <div class="form-actions">
        <button type="submit" class="btn btn-primary btn-large">Send</button>
      </div>
    </form>
  </div>

  <!-- Advisory -->
  <div class="inquiry-pane" data-pane="advisory">
    <div class="inquiry-sla"><strong>Response time:</strong> 2–5 business days. NDA available before deeper discussion.</div>
    <form class="form" data-validate data-success-message="Thanks — your advisory inquiry has been received. Replies typically come within 2–5 business days.">
      <div class="form-row">
        <div class="form-field">
          <label for="a-name">Name<span class="req">*</span></label>
          <input id="a-name" type="text" required>
          <div class="form-error">Required.</div>
        </div>
        <div class="form-field">
          <label for="a-org">Organization<span class="req">*</span></label>
          <input id="a-org" type="text" required>
          <div class="form-error">Required.</div>
        </div>
      </div>
      <div class="form-field">
        <label for="a-email">Email<span class="req">*</span></label>
        <input id="a-email" type="email" required>
        <div class="form-error">Valid email required.</div>
      </div>
      <div class="form-field">
        <label for="a-scope">Scope &amp; nature of question<span class="req">*</span></label>
        <textarea id="a-scope" required></textarea>
        <div class="form-error">Required.</div>
      </div>
      <div class="form-actions">
        <button type="submit" class="btn btn-primary btn-large">Send</button>
      </div>
    </form>
  </div>

  <!-- General -->
  <div class="inquiry-pane" data-pane="general">
    <div class="inquiry-sla"><strong>Response time:</strong> as time permits. Every message is read.</div>
    <form class="form" data-validate data-success-message="Thanks — your message has been received. Everything is read; replies come as time permits.">
      <div class="form-row">
        <div class="form-field">
          <label for="g-name">Name<span class="req">*</span></label>
          <input id="g-name" type="text" required>
          <div class="form-error">Required.</div>
        </div>
        <div class="form-field">
          <label for="g-email">Email<span class="req">*</span></label>
          <input id="g-email" type="email" required>
          <div class="form-error">Valid email required.</div>
        </div>
      </div>
      <div class="form-field">
        <label for="g-msg">Message<span class="req">*</span></label>
        <textarea id="g-msg" required></textarea>
        <div class="form-error">Required.</div>
      </div>
      <div class="form-actions">
        <button type="submit" class="btn btn-primary btn-large">Send</button>
      </div>
    </form>
  </div>

</div>
</section>
"""


def photos(prefix):
    """Auto-discover photos in assets/images/photos/ and render them.

    Filename convention: 'N - Author - [Event] - [Month YYYY].ext'
    The number controls display order (1 = first / newest).
    Caption is parsed automatically as 'Event — Month YYYY'.
    """
    from urllib.parse import quote
    photos_dir = os.path.join(ROOT, 'assets', 'images', 'photos')
    if not os.path.isdir(photos_dir):
        cards_html = '<p class="muted">No photos folder found.</p>'
    else:
        files = [
            fn for fn in os.listdir(photos_dir)
            if not fn.startswith('.')
            and fn.lower().rsplit('.', 1)[-1] in ('jpg', 'jpeg', 'png', 'webp')
        ]
        # Sort by leading number (1, 2, 3, ... 10, 11, ...)
        def sort_key(fn):
            head = fn.split(' - ', 1)[0].strip()
            try: return (0, int(head))
            except ValueError: return (1, fn)
        files.sort(key=sort_key)

        cards = []
        for fn in files:
            stem = fn.rsplit('.', 1)[0]
            parts = [p.strip() for p in stem.split(' - ')]
            # Expecting [number, author, event, date]
            if len(parts) >= 4:
                event = ' - '.join(parts[2:-1])
                date = parts[-1]
                caption = f'{event} — {date}'
            else:
                caption = stem
            url_fn = quote(fn)
            # Alt text includes Allen's name for SEO and screen readers; visible caption keeps it concise.
            alt_text = f'Gregory C. Allen — {caption}'
            cards.append(
                f'<a class="photo-card" href="{prefix}assets/images/photos/{url_fn}" target="_blank" rel="noopener">'
                f'<div class="photo-frame" style="background-image: url(\'{prefix}assets/images/photos/{url_fn}\');" '
                f'role="img" aria-label="{html.escape(alt_text)}"></div>'
                f'<div class="photo-caption">{html.escape(caption)}</div>'
                f'</a>'
            )
        cards_html = "\n  ".join(cards) if cards else '<p class="muted">No photos in folder.</p>'

    return f"""
<section class="page-hero section-bg-light">
<div class="container">
  <span class="eyebrow">Photos</span>
  <h1>Gregory C. Allen — Event, Media, and Congressional Testimony Photos</h1>
</div>
</section>

<section>
<div class="container">
  <div class="photo-grid">
  {cards_html}
  </div>
</div>
</section>
"""


def error_404(prefix):
    return f"""
<section class="error-page">
  <div class="error-code">404</div>
  <h1>This page is not where it should be.</h1>
  <p class="lede" style="max-width: 38rem; text-align: center;">The page you were looking for doesn't exist or has moved. Some places to try:</p>
  <div style="display: flex; gap: 0.6rem; flex-wrap: wrap; justify-content: center; margin-top: 1.5rem;">
    <a class="btn btn-outline" href="{prefix}index.html">Home</a>
    <a class="btn btn-outline" href="{prefix}publications/index.html">Publications</a>
    <a class="btn btn-outline" href="{prefix}press.html">Press</a>
    <a class="btn btn-outline" href="{prefix}contact.html">Contact</a>
  </div>
</section>
"""


# ============================================================
# Build
# ============================================================

PAGES = [
    ('index.html', 'Gregory C. Allen', home, ''),
    ('publications/index.html', 'Publications — Gregory C. Allen', writing_archive, 'writing'),
    ('publications/topics/us-china.html', 'US–China AI competition — Gregory C. Allen', topic_us_china, 'writing'),
    ('publications/topics/export-controls.html', 'Export controls — Gregory C. Allen', topic_export_controls, 'writing'),
    ('publications/topics/defense-ai.html', 'Defense AI — Gregory C. Allen', topic_defense_ai, 'writing'),
    ('publications/topics/ai-diplomacy.html', 'AI diplomacy — Gregory C. Allen', topic_ai_diplomacy, 'writing'),
    ('publications/topics/policy-safety-governance.html', 'AI Policy, Safety, and Governance — Gregory C. Allen', topic_policy_safety_governance, 'writing'),
    ('publications/choking-off-chinas-access.html', 'Choking Off China\'s Access to the Future of AI — Gregory C. Allen', writing_item_sample, 'writing'),
    ('podcast.html', 'Podcast — Gregory C. Allen', podcast, 'podcast'),
    ('press.html', 'Press — Gregory C. Allen', press, 'press'),
    ('photos.html', 'Photos — Gregory C. Allen', photos, 'photos'),
    ('contact.html', 'Contact — Gregory C. Allen', contact, 'contact'),
    ('404.html', 'Page not found — Gregory C. Allen', error_404, ''),
]


def build():
    written = []
    for path, title, fn, current in PAGES:
        depth = path.count('/')
        prefix = '../' * depth
        body = fn(prefix)
        full = page(title, body, prefix, current)
        out = os.path.join(ROOT, path)
        os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        with open(out, 'w', encoding='utf-8') as f:
            f.write(full)
        written.append((path, len(full)))
    return written


if __name__ == '__main__':
    written = build()
    for path, sz in written:
        print(f'{path}: {sz} bytes')
    print(f'\nTotal: {len(written)} pages')
