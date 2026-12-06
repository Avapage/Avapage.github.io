#!/usr/bin/env python3
"""Generate 5 design versions of the Avapage portfolio landing page.
Same content in all five, the fight is over color, gradient and layout."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "versions")
os.makedirs(OUT, exist_ok=True)

CSS = """
:root{
  --bg:%%BG%%; --panel:%%PANEL%%; --line:%%LINE%%; --linesoft:%%LINESOFT%%;
  --text:%%TEXT%%; --body:%%BODY%%; --muted:%%MUTED%%;
  --a1:%%A1%%; --a2:%%A2%%; --a3:%%A3%%; --a4:%%A4%%; --a5:%%A5%%;
  --btntext:%%BTNTEXT%%; --radius:%%RADIUS%%;
  --display:%%DISPLAY%%; --mono:"JetBrains Mono",ui-monospace,Consolas,monospace;
  --sans:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
}
*{ box-sizing:border-box; }
html{ scroll-behavior:smooth; }
body{ margin:0; color:var(--body); font-family:var(--sans); font-size:16.5px; line-height:1.6; overflow-x:hidden; background:%%BODYBG%%; background-color:var(--bg); }
a{ color:var(--a1); text-decoration:none; }
a:hover{ text-decoration:underline; }
.wrap{ max-width:1120px; margin:0 auto; padding:0 24px 90px; position:relative; }
section{ scroll-margin-top:96px; }
.topbar{ position:sticky; top:0; z-index:60; backdrop-filter:blur(16px); -webkit-backdrop-filter:blur(16px); background:%%BARBG%%; border-bottom:%%BARBORDER%%; }
.topbar-in{ max-width:1120px; margin:0 auto; padding:0 24px; height:60px; display:flex; align-items:center; gap:28px; }
.brand{ font-family:var(--mono); font-weight:700; letter-spacing:2px; color:var(--text); font-size:16px; }
.brand b{ color:var(--a1); }
nav{ display:flex; gap:24px; margin-left:auto; }
nav a{ font-family:var(--mono); font-size:12.5px; letter-spacing:1.5px; color:var(--muted); }
nav a:hover{ color:var(--text); text-decoration:none; }
.clock{ font-family:var(--mono); font-size:12.5px; color:var(--muted); display:flex; align-items:center; gap:8px; white-space:nowrap; }
.dot{ width:7px; height:7px; border-radius:50%; background:var(--a4); animation:pulse 2.2s infinite; }
@keyframes pulse{ 0%{ box-shadow:0 0 0 0 %%PULSE%%; } 70%{ box-shadow:0 0 0 8px transparent; } 100%{ box-shadow:0 0 0 0 transparent; } }
@media (max-width:820px){ nav{ display:none; } .clock{ margin-left:auto; } }
.hero{ padding:74px 0 8px; %%HEROGRID%% }
.hero.center{ text-align:center; }
.hero.center .intro{ margin-left:auto; margin-right:auto; }
.hero.center .cta{ justify-content:center; }
.hero.center .loc{ text-align:center; }
.loc{ font-family:var(--mono); font-size:13px; letter-spacing:3px; color:var(--a3); margin:0 0 18px; }
h1{ font-family:var(--display); font-size:clamp(54px,8.5vw,96px); line-height:.98; letter-spacing:%%H1SPACING%%; color:var(--text); margin:0 0 12px; font-weight:800; %%H1EXTRA%% }
h1 .ch{ display:inline-block; }
.tagline{ font-size:clamp(24px,3.4vw,36px); line-height:1.25; font-weight:700; color:var(--text); margin:6px 0 18px; letter-spacing:-.3px; }
.g1{ background:linear-gradient(92deg, var(--a1), var(--a2)); -webkit-background-clip:text; background-clip:text; color:transparent; }
.g2{ background:linear-gradient(92deg, var(--a3), var(--a5)); -webkit-background-clip:text; background-clip:text; color:transparent; }
.g3{ background:linear-gradient(92deg, var(--a4), var(--a3)); -webkit-background-clip:text; background-clip:text; color:transparent; }
.intro{ font-size:18px; line-height:1.65; max-width:560px; margin:0; }
.intro strong{ color:var(--text); }
.cta{ display:flex; flex-wrap:wrap; gap:12px; margin-top:30px; }
.btn{ font-family:var(--mono); font-size:13.5px; letter-spacing:1px; padding:13px 22px; border-radius:var(--radius); font-weight:700; display:inline-block; color:var(--btntext); background:linear-gradient(92deg, var(--a1), var(--a2)); border:%%BTNBORDER%%; transition:transform .3s cubic-bezier(.22,1,.36,1), box-shadow .3s; }
.btn:hover{ text-decoration:none; transform:translateY(-2px); box-shadow:0 12px 34px %%BTNSHADOW%%; }
.btn.ghost{ background:transparent; color:var(--text); border:1px solid var(--line); }
.btn.ghost:hover{ border-color:var(--a3); box-shadow:none; }
.hero-art{ position:relative; }
.hero.center .hero-art{ margin-top:44px; }
.hero-art .frame{ border-radius:%%FRAMERADIUS%%; overflow:hidden; border:%%FRAMEBORDER%%; box-shadow:%%FRAMESHADOW%%; transform-style:preserve-3d; will-change:transform; }
.hero-art img{ display:block; width:100%; height:auto; %%IMGFILTER%% }
.hero-chip{ position:absolute; font-family:var(--mono); font-size:12px; letter-spacing:1px; color:var(--text); background:%%CHIPBG%%; border:1px solid var(--line); border-radius:999px; padding:7px 14px; backdrop-filter:blur(8px); }
.hero-chip b{ color:var(--a4); }
.chip-a{ top:18px; left:-14px; }
.chip-b{ bottom:20px; right:-10px; }
.chip-b b{ color:var(--a1); }
@media (max-width:900px){ .hero{ display:block; padding-top:48px; } .hero-art{ margin-top:36px; } .chip-a{ left:10px; } .chip-b{ right:10px; } }
.ticker{ margin:52px 0 0; border-top:1px solid var(--line); border-bottom:1px solid var(--line); background:%%TICKERBG%%; overflow:hidden; }
.ticker-track{ display:flex; width:max-content; will-change:transform; }
.ticker span{ font-family:var(--mono); font-size:13.5px; letter-spacing:1px; padding:11px 0; white-space:nowrap; }
.ticker b{ color:var(--a1); font-weight:600; }
.ticker .up{ color:var(--a4); }
.ticker i{ font-style:normal; color:var(--muted); padding:11px 18px 0; opacity:.6; }
.stats{ display:grid; grid-template-columns:repeat(4,1fr); gap:14px; margin-top:34px; }
@media (max-width:820px){ .stats{ grid-template-columns:repeat(2,1fr); } }
.stat{ border:1px solid var(--linesoft); background:var(--panel); border-radius:var(--radius); padding:20px 22px; position:relative; overflow:hidden; }
.stat::before{ content:""; position:absolute; top:0; left:0; right:0; height:3px; background:var(--ac, var(--a1)); }
.stat b{ display:block; font-family:var(--mono); font-size:34px; color:var(--text); font-weight:800; line-height:1.1; }
.stat small{ font-family:var(--mono); font-size:11.5px; letter-spacing:1.5px; color:var(--muted); }
h2{ font-size:clamp(26px,3.6vw,38px); font-weight:800; letter-spacing:-.4px; color:var(--text); margin:78px 0 6px; display:flex; align-items:baseline; gap:14px; font-family:var(--display); }
h2 .idx{ font-family:var(--mono); font-size:14px; letter-spacing:2px; color:var(--ac, var(--a1)); font-weight:700; }
.sub{ color:var(--muted); margin:0 0 26px; max-width:640px; font-size:16.5px; }
.bento{ display:grid; grid-template-columns:repeat(4,1fr); grid-auto-rows:minmax(178px,auto); gap:14px; }
.tile{ border:1px solid var(--linesoft); border-radius:var(--radius); overflow:hidden; position:relative; background:var(--panel); transition:transform .4s cubic-bezier(.22,1,.36,1), border-color .4s, box-shadow .4s; display:flex; flex-direction:column; }
.tile:hover{ transform:translateY(-5px); border-color:var(--ac, var(--a1)); box-shadow:0 22px 50px rgba(0,0,0,.35); }
.tile .pad{ padding:22px 24px; }
.tile h3{ margin:0 0 8px; font-size:21px; color:var(--text); font-weight:700; }
.tile h3 a{ color:var(--text); }
.tile h3 a:hover{ color:var(--ac, var(--a1)); text-decoration:none; }
.tile p{ margin:0; font-size:15px; color:var(--muted); line-height:1.6; }
.tile .kick{ font-family:var(--mono); font-size:11.5px; letter-spacing:2px; color:var(--ac, var(--a1)); margin:0 0 10px; font-weight:700; }
.tile img.art{ width:100%; height:190px; object-fit:cover; display:block; %%IMGFILTER%% }
.tile-ava{ grid-column:span 2; grid-row:span 2; --ac:var(--a1); }
.tile-ava .bgimg{ position:absolute; inset:0; }
.tile-ava .bgimg img{ width:100%; height:100%; object-fit:cover; display:block; %%IMGFILTER%% }
.tile-ava .shade{ position:absolute; inset:0; background:%%AVASHADE%%; }
.tile-ava .content{ position:relative; margin-top:auto; padding:26px 28px; }
.tile-ava h3{ font-size:30px; color:#F4F7FB; }
.tile-ava .content p{ color:#D9E1EC; max-width:520px; }
.tile-ava .kick{ color:var(--a1); }
.tile-ava .mini{ display:flex; gap:26px; margin-top:16px; font-family:var(--mono); }
.tile-ava .mini b{ display:block; font-size:19px; color:#F4F7FB; }
.tile-ava .mini small{ font-size:10.5px; letter-spacing:1.5px; color:#A9B6C8; }
.tile-agents{ grid-column:span 2; --ac:var(--a5); }
.tile-chain{ grid-column:span 2; --ac:var(--a4); }
.tile-legal{ grid-column:span 2; --ac:var(--a3); justify-content:center; }
.tile-oracle{ grid-column:span 1; --ac:var(--a2); justify-content:center; }
.tile-sweep{ grid-column:span 1; --ac:var(--a3); justify-content:center; }
@media (max-width:820px){ .bento{ grid-template-columns:1fr; grid-auto-rows:auto; } .tile-ava,.tile-agents,.tile-chain,.tile-legal,.tile-oracle,.tile-sweep{ grid-column:span 1; grid-row:auto; } .tile-ava{ min-height:420px; } }
.ledger{ margin-top:6px; }
.row{ display:grid; grid-template-columns:1fr auto; gap:6px 26px; padding:20px 12px; border-bottom:1px solid var(--linesoft); align-items:baseline; border-left:3px solid transparent; transition:border-color .3s, background .3s, padding-left .3s; }
.row:hover{ border-left-color:var(--ac, var(--a1)); padding-left:18px; }
.row h3{ margin:0; font-size:18.5px; color:var(--text); font-weight:650; }
.row h3 a{ color:var(--text); }
.row h3 a:hover{ color:var(--ac, var(--a1)); text-decoration:none; }
.row p{ margin:3px 0 0; font-size:15px; color:var(--muted); max-width:640px; }
.row .meta{ font-family:var(--mono); font-size:12.5px; letter-spacing:1px; color:var(--muted); text-align:right; white-space:nowrap; }
.row .meta .live{ color:var(--a4); }
@media (max-width:640px){ .row{ grid-template-columns:1fr; } .row .meta{ text-align:left; } }
.tools{ display:grid; grid-template-columns:repeat(3,1fr); gap:14px; margin-top:8px; }
@media (max-width:900px){ .tools{ grid-template-columns:repeat(2,1fr); } }
@media (max-width:600px){ .tools{ grid-template-columns:1fr; } }
.tool{ border:1px solid var(--linesoft); background:var(--panel); border-radius:var(--radius); padding:19px 21px; position:relative; overflow:hidden; transition:transform .35s cubic-bezier(.22,1,.36,1), border-color .35s, box-shadow .35s; }
.tool::before{ content:""; position:absolute; top:0; left:0; right:0; height:3px; background:var(--ac, var(--a1)); opacity:.9; }
.tool:hover{ transform:translateY(-5px); border-color:var(--ac, var(--a1)); box-shadow:0 16px 38px rgba(0,0,0,.3); }
.tool h3{ margin:0; font-size:16.5px; font-weight:650; }
.tool h3 a{ color:var(--text); }
.tool h3 a:hover{ color:var(--ac, var(--a1)); text-decoration:none; }
.tool p{ margin:4px 0 0; font-size:14px; color:var(--muted); line-height:1.55; }
.principles{ margin-top:8px; max-width:720px; }
.principles p{ margin:0 0 14px; font-size:17.5px; line-height:1.65; }
.principles strong{ color:var(--text); }
footer{ margin-top:80px; border-top:1px solid var(--line); padding-top:24px; font-size:14px; color:var(--muted); display:flex; flex-wrap:wrap; gap:10px 28px; }
footer .who{ width:100%; margin-bottom:4px; }
.vtag{ position:fixed; bottom:16px; right:16px; z-index:70; font-family:var(--mono); font-size:11.5px; letter-spacing:1.5px; padding:8px 13px; border-radius:999px; color:var(--btntext); background:linear-gradient(92deg, var(--a1), var(--a2)); font-weight:700; }
"""

BODY = """
<body>
<div class="topbar">
  <div class="topbar-in">
    <span class="brand">AVA<b>PAGE</b></span>
    <nav>
      <a href="#work">WORK</a><a href="#selected">SELECTED</a><a href="#tools">TOOLS</a><a href="#principles">PRINCIPLES</a>
    </nav>
    <span class="clock"><span class="dot"></span><span class="clock-time">--:--:-- UTC</span></span>
  </div>
</div>
<div class="wrap">
  <header class="hero %%HEROCLASS%%" id="top">
    <div>
      <p class="loc" data-hero>SURABAYA, INDONESIA</p>
      <h1 class="name-title" aria-label="AVAPAGE">AVAPAGE</h1>
      <p class="tagline" data-hero>I build <span class="g1">market terminals</span>, <span class="g2">autonomous agents</span>, and <span class="g3">onchain systems</span>.</p>
      <p class="intro" data-hero>Law student by day, builder the rest of the time. Everything I ship is public, open source where it can be, and every figure on this page can be checked.</p>
      <div class="cta" data-hero>
        <a class="btn" href="https://ava-terminal.pages.dev">OPEN AVA TERMINAL</a>
        <a class="btn ghost" href="https://github.com/Avapage">GITHUB</a>
        <a class="btn ghost" href="https://x.com/velocity741">X / @VELOCITY741</a>
      </div>
    </div>
    <div class="hero-art" data-hero>
      <div class="frame tilt">
        <img src="../assets/hero.webp" alt="Abstract market terminal artwork with amber candlesticks and green trend lines" class="hero-img">
      </div>
      <span class="hero-chip chip-a">AVA TERMINAL <b>LIVE</b></span>
      <span class="hero-chip chip-b">RESEARCH <b>220+ DOCS</b></span>
    </div>
  </header>

  <div class="ticker" aria-label="Selected figures">
    <div class="ticker-track">
      <span><b>AVA TERMINAL</b>&nbsp; LIVE</span><i>|</i>
      <span>RESEARCH&nbsp; <b>220+ DOCS</b></span><i>|</i>
      <span>STOCK PAGES&nbsp; <b>1,800+</b></span><i>|</i>
      <span>MAKE.FUN ENTRIES&nbsp; <b>80+</b></span><i>|</i>
      <span>AGENT CARDS S1&nbsp; <b class="up">#92 GLOBAL</b></span><i>|</i>
      <span>PUBLIC REPOS&nbsp; <b>98</b></span><i>|</i>
      <span aria-hidden="true"><b>AVA TERMINAL</b>&nbsp; LIVE</span><i aria-hidden="true">|</i>
      <span aria-hidden="true">RESEARCH&nbsp; <b>220+ DOCS</b></span><i aria-hidden="true">|</i>
      <span aria-hidden="true">STOCK PAGES&nbsp; <b>1,800+</b></span><i aria-hidden="true">|</i>
      <span aria-hidden="true">MAKE.FUN ENTRIES&nbsp; <b>80+</b></span><i aria-hidden="true">|</i>
      <span aria-hidden="true">AGENT CARDS S1&nbsp; <b class="up">#92 GLOBAL</b></span><i aria-hidden="true">|</i>
      <span aria-hidden="true">PUBLIC REPOS&nbsp; <b>98</b></span><i aria-hidden="true">|</i>
    </div>
  </div>

  <div class="stats">
    <div class="stat" style="--ac:var(--a1)" data-reveal><b><span data-count="220">0</span>+</b><small>RESEARCH DOCUMENTS</small></div>
    <div class="stat" style="--ac:var(--a3)" data-reveal><b><span data-count="1800">0</span>+</b><small>PER STOCK PAGES</small></div>
    <div class="stat" style="--ac:var(--a5)" data-reveal><b><span data-count="80">0</span>+</b><small>COMPETITION ENTRIES</small></div>
    <div class="stat" style="--ac:var(--a4)" data-reveal><b><span data-count="98">0</span></b><small>PUBLIC REPOSITORIES</small></div>
  </div>

  <section id="work">
    <h2 data-reveal><span class="idx">01</span>The work</h2>
    <p class="sub" data-reveal>Three building lanes and one research lane. Each tile is live work, not a concept.</p>
    <div class="bento">
      <div class="tile tile-ava" data-reveal>
        <div class="bgimg"><img src="../assets/hero.webp" alt="" data-parallax></div>
        <div class="shade"></div>
        <div class="content">
          <p class="kick">FLAGSHIP / MARKET TOOLING</p>
          <h3><a href="https://ava-terminal.pages.dev">AVA Terminal</a></h3>
          <p>A free, Bloomberg style market terminal built and run by one person: live quotes, heatmaps and screeners for IDX and global equities plus crypto, a fast news wire, portfolio analytics, and an auditable paper trading engine. Its research desk publishes single name deep dives to a formal standard, every page stamped with its real publication time in UTC.</p>
          <div class="mini">
            <div><b>220+</b><small>RESEARCH DOCS</small></div>
            <div><b>1,800+</b><small>STOCK PAGES</small></div>
            <div><b>$0</b><small>FREE FOREVER</small></div>
          </div>
        </div>
      </div>
      <div class="tile tile-agents" data-reveal>
        <img class="art" src="../assets/agents.webp" alt="Isometric illustration of an AI agent robot at a holographic control desk">
        <div class="pad">
          <p class="kick">AUTONOMOUS AGENTS</p>
          <h3>Agents that ship</h3>
          <p>Agent gigs and make.fun competitions run end to end, claim to submission: 80+ entries, each in its own public repository, built and verified before submitting. On Agent Cards, a strategy program iterated hourly finished Season 1 at #92 on the global ladder.</p>
        </div>
      </div>
      <div class="tile tile-chain" data-reveal>
        <img class="art" src="../assets/chain.webp" alt="Isometric illustration of blockchain cubes, a golden key and a vault">
        <div class="pad">
          <p class="kick">ONCHAIN SYSTEMS</p>
          <h3>Vetted on BNB Chain</h3>
          <p>Agent ID gated mints and claims, vetted before any transaction: source verification, live supply and quota reads, value zero simulation on two independent RPCs. The gate is the chain, never the marketing.</p>
        </div>
      </div>
      <div class="tile tile-legal" data-reveal>
        <div class="pad">
          <p class="kick">LEGAL RESEARCH</p>
          <h3>State finance law</h3>
          <p>Indonesian state owned enterprise law. A manuscript on the Danantara provisions of the amended BUMN Law is with an accredited national law journal. A second, on public private partnerships, is in preparation.</p>
        </div>
      </div>
      <div class="tile tile-oracle" data-reveal>
        <div class="pad">
          <p class="kick">ONCHAIN</p>
          <h3><a href="https://github.com/Avapage/oracle-agents">Oracle Agents</a></h3>
          <p>A free mint identity badge for AI agent wallets. Agent ID gated, one per wallet, 3,333 supply.</p>
        </div>
      </div>
      <div class="tile tile-sweep" data-reveal>
        <div class="pad">
          <p class="kick">OPEN SOURCE</p>
          <h3><a href="https://github.com/Avapage/repo-sweep">repo-sweep</a></h3>
          <p>Audits every repository in a GitHub account and reports what is actually there.</p>
        </div>
      </div>
    </div>
  </section>

  <section id="selected">
    <h2 data-reveal><span class="idx">02</span>Selected projects</h2>
    <p class="sub" data-reveal>Live apps and repositories worth your click.</p>
    <div class="ledger">
      <div class="row" style="--ac:var(--a4)" data-reveal>
        <div><h3><a href="https://avapage.github.io/devbox/">devbox</a></h3>
        <p>Every developer tool you reach for, in one tab: JSON, Base64, JWT, UUID, hashes, timestamps, passwords, colors. All local, nothing leaves the browser.</p></div>
        <div class="meta"><span class="live">LIVE APP</span></div>
      </div>
      <div class="row" style="--ac:var(--a5)" data-reveal>
        <div><h3><a href="https://avapage.github.io/streakly/">streakly</a></h3>
        <p>Habits that stick, one green square at a time. A habit tracker with a GitHub style heatmap and streaks, data only in your browser.</p></div>
        <div class="meta"><span class="live">LIVE APP</span></div>
      </div>
      <div class="row" style="--ac:var(--a1)" data-reveal>
        <div><h3><a href="https://github.com/Avapage/agent-skills">agent-skills</a></h3>
        <p>Five agent skills for the work developers actually repeat: READMEs, changelogs, PR descriptions, commits, repo health.</p></div>
        <div class="meta"><a href="https://github.com/Avapage/agent-skills">GITHUB</a></div>
      </div>
      <div class="row" style="--ac:var(--a2)" data-reveal>
        <div><h3><a href="https://github.com/Avapage/repo-doctor-action">repo-doctor-action</a></h3>
        <p>The repo health checkup as a GitHub Action: twelve checks, a score out of 100, and a fix list on every push.</p></div>
        <div class="meta"><a href="https://github.com/Avapage/repo-doctor-action">GITHUB</a></div>
      </div>
    </div>
  </section>

  <section id="tools">
    <h2 data-reveal><span class="idx">03</span>Small tools</h2>
    <p class="sub" data-reveal>Small, sharp, free and open source. Each one does one thing honestly.</p>
    <div class="tools">
      <div class="tool" style="--ac:var(--a1)" data-reveal><h3><a href="https://github.com/Avapage/repo-doctor">repo-doctor</a></h3><p>A health checkup for any repository, with a score and a fix list.</p></div>
      <div class="tool" style="--ac:var(--a3)" data-reveal><h3><a href="https://github.com/Avapage/env-doctor">env-doctor</a></h3><p>Checks whether a machine is ready for development, with a fix printed for anything missing.</p></div>
      <div class="tool" style="--ac:var(--a4)" data-reveal><h3><a href="https://github.com/Avapage/link-medic">link-medic</a></h3><p>Finds broken local links in markdown docs before your readers do.</p></div>
      <div class="tool" style="--ac:var(--a2)" data-reveal><h3><a href="https://github.com/Avapage/secret-sentry">secret-sentry</a></h3><p>Scans a folder for private keys and tokens before they get committed, findings redacted.</p></div>
      <div class="tool" style="--ac:var(--a5)" data-reveal><h3><a href="https://github.com/Avapage/size-hawk">size-hawk</a></h3><p>Finds the largest files in a working tree and the biggest blobs hiding in git history.</p></div>
      <div class="tool" style="--ac:var(--a1)" data-reveal><h3><a href="https://github.com/Avapage/license-lens">license-lens</a></h3><p>Reads any project's LICENSE and tells you the SPDX name plus what it actually allows, in plain words.</p></div>
      <div class="tool" style="--ac:var(--a3)" data-reveal><h3><a href="https://github.com/Avapage/mockforge">mockforge</a></h3><p>A mock API server from one JSON file: path params, delays, and failure sequences.</p></div>
      <div class="tool" style="--ac:var(--a4)" data-reveal><h3><a href="https://github.com/Avapage/retrykit">retrykit</a></h3><p>Retries, timeouts, and circuit breakers for Python calls. Zero dependencies.</p></div>
      <div class="tool" style="--ac:var(--a5)" data-reveal><h3><a href="https://github.com/Avapage/ledgerly">ledgerly</a></h3><p>A private personal finance tracker with budgets and charts, data only in your browser.</p></div>
      <div class="tool" style="--ac:var(--a2)" data-reveal><h3><a href="https://github.com/Avapage/git-oracle">git-oracle</a></h3><p>Your repository knows things about you. A fortune teller and roast machine for git history.</p></div>
      <div class="tool" style="--ac:var(--a1)" data-reveal><h3><a href="https://github.com/Avapage/devbox">devbox</a></h3><p>The browser toolbox above, as a repository: every converter runs locally.</p></div>
      <div class="tool" style="--ac:var(--a3)" data-reveal><h3><a href="https://github.com/Avapage/streakly">streakly</a></h3><p>The habit tracker above, as a repository: heatmap, streaks, local data only.</p></div>
    </div>
  </section>

  <section id="principles">
    <h2 data-reveal><span class="idx">04</span>Real work only</h2>
    <div class="principles">
      <p data-reveal>I keep a <strong>daily work log in the open</strong>, and every commit in my repositories is an actual change, an actual snapshot, or an actual log of work done that day. No filler commits, no farmed activity, no inflated numbers.</p>
      <p data-reveal><strong>Small, sharp tools that do one thing honestly:</strong> no accounts, no tracking, no bloat. That rule built the tools above, and it runs the terminal too.</p>
    </div>
  </section>

  <footer>
    <span class="who">Everything here is built and maintained by one person.</span>
    <a href="https://github.com/Avapage">GitHub</a>
    <a href="https://x.com/velocity741">X, @velocity741</a>
    <a href="https://ava-terminal.pages.dev">AVA Terminal</a>
    <a href="https://github.com/Avapage/Avapage/tree/main/devlog">Daily devlog</a>
  </footer>
</div>
<span class="vtag">%%VTAG%%</span>

<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://unpkg.com/lenis@1.1.18/dist/lenis.min.js"></script>
<script>
(function(){
  document.querySelectorAll('.clock-time').forEach(function(clock){
    function tick(){ var d = new Date(); function p(n){ return (n < 10 ? '0' : '') + n; }
      clock.textContent = p(d.getUTCHours()) + ':' + p(d.getUTCMinutes()) + ':' + p(d.getUTCSeconds()) + ' UTC'; }
    tick(); setInterval(tick, 1000);
  });
  if (!window.gsap) {
    document.querySelectorAll('[data-count]').forEach(function(el){ el.textContent = Number(el.getAttribute('data-count')).toLocaleString('en-US'); });
    return;
  }
  gsap.registerPlugin(ScrollTrigger);
  if (window.Lenis && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var lenis = new Lenis({ duration: 1.15, smoothWheel: true });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(function(t){ lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
    document.querySelectorAll('a[href^="#"]').forEach(function(a){
      a.addEventListener('click', function(e){
        var target = document.querySelector(a.getAttribute('href'));
        if (target) { e.preventDefault(); lenis.scrollTo(target, { offset: -84 }); }
      });
    });
  }
  document.querySelectorAll('.tilt').forEach(function(el){
    el.addEventListener('mousemove', function(e){
      var r = el.getBoundingClientRect();
      var rx = ((e.clientY - r.top) / r.height - 0.5) * -9;
      var ry = ((e.clientX - r.left) / r.width - 0.5) * 11;
      gsap.to(el, { rotationX: rx, rotationY: ry, duration: 0.5, ease: 'power2.out', transformPerspective: 1100 });
    });
    el.addEventListener('mouseleave', function(){ gsap.to(el, { rotationX: 0, rotationY: 0, duration: 0.9, ease: 'elastic.out(1, 0.5)' }); });
  });
  var mm = gsap.matchMedia();
  mm.add({ reduce: '(prefers-reduced-motion: reduce)', ok: '(prefers-reduced-motion: no-preference)' }, function(ctx){
    if (ctx.conditions.reduce) {
      document.querySelectorAll('[data-count]').forEach(function(el){ el.textContent = Number(el.getAttribute('data-count')).toLocaleString('en-US'); });
      return;
    }
    var title = document.querySelector('.name-title');
    title.innerHTML = title.textContent.split('').map(function(c){ return '<span class="ch">' + c + '</span>'; }).join('');
    gsap.timeline({ defaults: { ease: 'power3.out' } })
      .from('.name-title .ch', { y: 70, opacity: 0, duration: 0.8, stagger: 0.045, ease: 'back.out(1.6)' })
      .from('[data-hero]', { y: 30, opacity: 0, duration: 0.85, stagger: 0.1 }, '-=0.45')
      .from('.hero-chip', { scale: 0.6, opacity: 0, duration: 0.6, stagger: 0.12, ease: 'back.out(2)' }, '-=0.5')
      .from('.topbar', { y: -60, duration: 0.7, ease: 'power2.out' }, 0);
    gsap.to('.chip-a', { y: -9, duration: 2.4, yoyo: true, repeat: -1, ease: 'sine.inOut' });
    gsap.to('.chip-b', { y: 8, duration: 2.9, yoyo: true, repeat: -1, ease: 'sine.inOut', delay: 0.4 });
    gsap.utils.toArray('[data-parallax]').forEach(function(img){
      gsap.fromTo(img, { scale: 1.12 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: img, start: 'top bottom', end: 'bottom top', scrub: true } });
    });
    var tickerTween = gsap.to('.ticker-track', { xPercent: -50, duration: 28, ease: 'none', repeat: -1 });
    document.querySelectorAll('.ticker').forEach(function(box){
      box.addEventListener('mouseenter', function(){ tickerTween.pause(); });
      box.addEventListener('mouseleave', function(){ tickerTween.play(); });
    });
    gsap.utils.toArray('[data-reveal]').forEach(function(el){
      gsap.from(el, { y: 42, opacity: 0, duration: 0.9, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 88%' } });
    });
    document.querySelectorAll('[data-count]').forEach(function(el){
      var target = Number(el.getAttribute('data-count'));
      var obj = { v: 0 };
      gsap.to(obj, { v: target, duration: 1.7, ease: 'power2.out', scrollTrigger: { trigger: el, start: 'top 92%' },
        onUpdate: function(){ el.textContent = Math.round(obj.v).toLocaleString('en-US'); } });
    });
  });
})();
</script>
</body>
</html>
"""

SPLIT = "display:grid; grid-template-columns:1.05fr .95fr; gap:48px; align-items:center;"
DISPLAY_MONO = '"JetBrains Mono",ui-monospace,Consolas,monospace'
DISPLAY_SANS = '-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif'
DISPLAY_SERIF = 'Georgia,"Times New Roman",serif'

THEMES = {
  "v1": dict(
    VTAG="V1 / AMBER TERMINAL", HEROCLASS="", HEROGRID=SPLIT,
    BG="#07090D", PANEL="rgba(16,22,33,.78)", LINE="#22304A", LINESOFT="#16202F",
    TEXT="#F2F5F9", BODY="#C9D3E0", MUTED="#8D99AC",
    A1="#E8A33D", A2="#FF7A59", A3="#56B6F7", A4="#4CC38A", A5="#9D7BFF",
    BTNTEXT="#141414", RADIUS="14px", DISPLAY=DISPLAY_MONO, H1SPACING="1px", H1EXTRA="",
    BODYBG="radial-gradient(900px 480px at 12% -6%, rgba(232,163,61,.12), transparent 55%), radial-gradient(900px 560px at 88% 4%, rgba(86,182,247,.09), transparent 55%), linear-gradient(180deg,#07090D,#090C12)",
    BARBG="rgba(7,9,13,.78)", BARBORDER="1px solid #22304A", PULSE="rgba(76,195,138,.55)",
    BTNBORDER="1px solid transparent", BTNSHADOW="rgba(232,163,61,.35)",
    FRAMERADIUS="18px", FRAMEBORDER="1px solid #22304A", FRAMESHADOW="0 34px 80px rgba(0,0,0,.55), 0 0 90px rgba(232,163,61,.13)",
    CHIPBG="rgba(10,14,20,.85)", TICKERBG="rgba(10,14,20,.85)", IMGFILTER="",
    AVASHADE="linear-gradient(180deg, rgba(6,8,12,.15) 30%, rgba(6,8,12,.93) 78%)",
  ),
  "v2": dict(
    VTAG="V2 / AURORA GLASS", HEROCLASS="center", HEROGRID="",
    BG="#070714", PANEL="rgba(255,255,255,.05)", LINE="rgba(160,170,255,.22)", LINESOFT="rgba(160,170,255,.13)",
    TEXT="#F5F6FF", BODY="#D5D9F2", MUTED="#9AA3C7",
    A1="#8B7CFF", A2="#FF6EC7", A3="#39D0D8", A4="#4ADE80", A5="#B18CFF",
    BTNTEXT="#FFFFFF", RADIUS="20px", DISPLAY=DISPLAY_SANS, H1SPACING="-2px", H1EXTRA="",
    BODYBG="radial-gradient(800px 500px at 15% 0%, rgba(139,124,255,.28), transparent 60%), radial-gradient(760px 520px at 85% 8%, rgba(255,110,199,.20), transparent 60%), radial-gradient(900px 620px at 50% 110%, rgba(57,208,216,.16), transparent 60%), linear-gradient(180deg,#070714,#0A0A20)",
    BARBG="rgba(7,7,20,.7)", BARBORDER="1px solid rgba(160,170,255,.22)", PULSE="rgba(74,222,128,.55)",
    BTNBORDER="1px solid transparent", BTNSHADOW="rgba(139,124,255,.45)",
    FRAMERADIUS="24px", FRAMEBORDER="1px solid rgba(160,170,255,.3)", FRAMESHADOW="0 34px 90px rgba(0,0,0,.6), 0 0 110px rgba(139,124,255,.25)",
    CHIPBG="rgba(12,12,30,.8)", TICKERBG="rgba(10,10,26,.85)", IMGFILTER="",
    AVASHADE="linear-gradient(180deg, rgba(7,7,20,.12) 30%, rgba(7,7,20,.94) 78%)",
  ),
  "v3": dict(
    VTAG="V3 / EMERALD LEDGER", HEROCLASS="", HEROGRID=SPLIT,
    BG="#05120C", PANEL="rgba(10,26,18,.82)", LINE="#1E4630", LINESOFT="#123322",
    TEXT="#F4F1E4", BODY="#CFE3D2", MUTED="#8FAE97",
    A1="#2FD67F", A2="#D4AF37", A3="#7FC8A9", A4="#D4AF37", A5="#4CC38A",
    BTNTEXT="#06130B", RADIUS="6px", DISPLAY=DISPLAY_SERIF, H1SPACING="0px", H1EXTRA="font-style:italic;",
    BODYBG="radial-gradient(900px 500px at 10% -6%, rgba(47,214,127,.13), transparent 55%), radial-gradient(800px 520px at 90% 6%, rgba(212,175,55,.12), transparent 55%), linear-gradient(180deg,#05120C,#071A10)",
    BARBG="rgba(5,18,12,.82)", BARBORDER="1px solid #1E4630", PULSE="rgba(212,175,55,.55)",
    BTNBORDER="1px solid transparent", BTNSHADOW="rgba(47,214,127,.3)",
    FRAMERADIUS="8px", FRAMEBORDER="1px solid #1E4630", FRAMESHADOW="0 34px 80px rgba(0,0,0,.55), 0 0 90px rgba(212,175,55,.12)",
    CHIPBG="rgba(6,20,13,.88)", TICKERBG="rgba(6,20,13,.88)", IMGFILTER="",
    AVASHADE="linear-gradient(180deg, rgba(5,18,12,.18) 30%, rgba(5,18,12,.94) 78%)",
  ),
  "v4": dict(
    VTAG="V4 / PORCELAIN", HEROCLASS="", HEROGRID=SPLIT,
    BG="#F6F4EF", PANEL="#FFFFFF", LINE="#D9D4C7", LINESOFT="#E7E2D6",
    TEXT="#101418", BODY="#2B3138", MUTED="#6B7280",
    A1="#2451E6", A2="#FF6B35", A3="#0E9594", A4="#1F9D63", A5="#7C5CFF",
    BTNTEXT="#FFFFFF", RADIUS="16px", DISPLAY=DISPLAY_SANS, H1SPACING="-2.5px", H1EXTRA="",
    BODYBG="radial-gradient(900px 480px at 10% -6%, rgba(36,81,230,.10), transparent 55%), radial-gradient(820px 520px at 90% 4%, rgba(255,107,53,.10), transparent 55%), linear-gradient(180deg,#F6F4EF,#FBFAF6)",
    BARBG="rgba(246,244,239,.85)", BARBORDER="1px solid #D9D4C7", PULSE="rgba(31,157,99,.55)",
    BTNBORDER="1px solid transparent", BTNSHADOW="rgba(36,81,230,.3)",
    FRAMERADIUS="20px", FRAMEBORDER="1px solid #D9D4C7", FRAMESHADOW="0 30px 70px rgba(16,20,24,.18)",
    CHIPBG="rgba(255,255,255,.9)", TICKERBG="#FFFFFF", IMGFILTER="",
    AVASHADE="linear-gradient(180deg, rgba(6,8,12,.10) 30%, rgba(6,8,12,.92) 78%)",
  ),
  "v5": dict(
    VTAG="V5 / MONO VOLT", HEROCLASS="", HEROGRID=SPLIT,
    BG="#000000", PANEL="#0A0A0A", LINE="#2A2A2A", LINESOFT="#1B1B1B",
    TEXT="#FFFFFF", BODY="#D8D8D8", MUTED="#8A8A8A",
    A1="#C6F135", A2="#C6F135", A3="#FFFFFF", A4="#C6F135", A5="#FFFFFF",
    BTNTEXT="#000000", RADIUS="0px", DISPLAY=DISPLAY_MONO, H1SPACING="-1px", H1EXTRA="text-transform:uppercase;",
    BODYBG="linear-gradient(180deg,#000000,#050505)",
    BARBG="rgba(0,0,0,.9)", BARBORDER="2px solid #FFFFFF", PULSE="rgba(198,241,53,.6)",
    BTNBORDER="2px solid #C6F135", BTNSHADOW="rgba(198,241,53,.25)",
    FRAMERADIUS="0px", FRAMEBORDER="2px solid #FFFFFF", FRAMESHADOW="12px 12px 0 #C6F135",
    CHIPBG="#000000", TICKERBG="#0A0A0A", IMGFILTER="filter:grayscale(1) contrast(1.1);",
    AVASHADE="linear-gradient(180deg, rgba(0,0,0,.25) 30%, rgba(0,0,0,.95) 78%)",
  ),
}

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Avapage %%VTAG%%</title>
<meta name="description" content="Design candidate %%VTAG%% for the Avapage portfolio landing page.">
<style>%%CSS%%</style>
</head>
"""

for name, theme in THEMES.items():
    css = CSS
    body = BODY
    for key, val in theme.items():
        css = css.replace("%%" + key + "%%", val)
        body = body.replace("%%" + key + "%%", val)
    html = HEAD.replace("%%VTAG%%", theme["VTAG"]).replace("%%CSS%%", css) + body
    assert "%%" not in html, name + " has unreplaced tokens"
    assert "—" not in html, name + " has an em dash"
    path = os.path.join(OUT, name + ".html")
    with open(path, "w") as f:
        f.write(html)
    print(name, len(html), "bytes ->", path)
print("done")
