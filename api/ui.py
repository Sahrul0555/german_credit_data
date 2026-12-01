"""Vercel dashboard interface."""

HOME_HTML = r"""<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#f5f7fb">
  <title>Segmentasi Risiko Kredit | German Credit</title>
  <style>
    :root {
      color-scheme: light;
      --ink: #17243b;
      --muted: #748198;
      --line: #e7ebf2;
      --paper: #fff;
      --canvas: #f5f7fb;
      --blue: #315be8;
      --blue-dark: #2448c6;
      --blue-soft: #edf2ff;
      --teal: #0e9f91;
      --green: #16835d;
      --amber: #a66008;
      --red: #bd3b4b;
      --shadow: 0 8px 28px rgba(28, 43, 74, .055);
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      background: var(--canvas);
      color: var(--ink);
      font: 14px/1.55 Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif;
    }
    button, input, select { font: inherit; }
    button { cursor: pointer; }
    .shell { display: flex; min-height: 100vh; }
    .sidebar {
      width: 252px; flex: 0 0 252px; min-height: 100vh; padding: 25px 17px;
      background: #fff; border-right: 1px solid var(--line); display: flex; flex-direction: column;
    }
    .brand { display: flex; align-items: center; gap: 12px; padding: 2px 9px 28px; }
    .brand-mark {
      display: grid; width: 39px; height: 39px; place-items: center; border-radius: 12px;
      color: white; font-size: 19px; font-weight: 800;
      background: linear-gradient(145deg, #4278f5, #2548c9);
      box-shadow: 0 6px 14px rgba(49, 91, 232, .24);
    }
    .brand-name { font-size: 14px; font-weight: 750; letter-spacing: -.2px; }
    .brand-sub { color: var(--muted); font-size: 11px; margin-top: 1px; }
    .nav-label { color: #a0a9b8; font-size: 10px; font-weight: 750; letter-spacing: 1.15px; padding: 7px 12px 9px; text-transform: uppercase; }
    .nav { display: grid; gap: 5px; }
    .nav button {
      display: flex; align-items: center; gap: 12px; border: 0; border-radius: 9px;
      background: transparent; color: #617087; padding: 10px 12px; text-align: left;
      font-size: 13px; font-weight: 570; transition: .15s ease;
    }
    .nav button:hover { color: var(--blue); background: #f5f7ff; }
    .nav button.active { color: var(--blue); background: var(--blue-soft); font-weight: 700; }
    .nav-icon { width: 19px; text-align: center; font-size: 16px; }
    .side-note { margin-top: auto; padding: 15px 12px 2px; color: #8a95a7; font-size: 11px; line-height: 1.65; }
    .side-note strong { color: #58667d; display: block; font-size: 11px; margin-bottom: 4px; }
    .main { flex: 1; min-width: 0; }
    .topbar {
      height: 70px; padding: 0 38px; display: flex; align-items: center; justify-content: space-between;
      border-bottom: 1px solid var(--line); background: rgba(255,255,255,.82);
    }
    .crumb { color: var(--muted); font-size: 12px; }
    .crumb strong { color: var(--ink); font-weight: 650; }
    .top-meta { display: flex; align-items: center; gap: 10px; color: #617087; font-size: 12px; }
    .status-dot { width: 8px; height: 8px; border-radius: 50%; background: #20a477; box-shadow: 0 0 0 3px #e6f7f0; }
    .content { width: min(1190px, 100%); margin: 0 auto; padding: 31px 38px 48px; }
    .page-head { display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; margin-bottom: 23px; }
    .eyebrow { color: var(--blue); font-size: 10px; font-weight: 750; letter-spacing: 1.1px; text-transform: uppercase; margin-bottom: 7px; }
    h1 { margin: 0; font-size: clamp(24px, 3vw, 30px); line-height: 1.2; letter-spacing: -.8px; }
    h2 { margin: 0; font-size: 16px; letter-spacing: -.25px; }
    h3 { margin: 0; font-size: 13px; }
    .lead { max-width: 720px; margin: 9px 0 0; color: var(--muted); font-size: 13px; }
    .button {
      border: 1px solid var(--line); border-radius: 8px; padding: 9px 13px;
      background: white; color: #4a5870; font-size: 12px; font-weight: 650;
    }
    .button:hover { border-color: #b6c4ee; color: var(--blue); }
    .button.primary { border-color: var(--blue); background: var(--blue); color: white; box-shadow: 0 4px 11px rgba(49,91,232,.16); }
    .button.primary:hover { background: var(--blue-dark); }
    .hero {
      position: relative; overflow: hidden; min-height: 218px; padding: 31px 34px;
      border-radius: 15px; color: white; background: linear-gradient(112deg, #233d9b 0%, #315be8 58%, #4386ee 100%);
      box-shadow: 0 12px 28px rgba(49,91,232,.17); margin-bottom: 20px;
    }
    .hero:after { content: ""; position: absolute; width: 300px; height: 300px; border: 1px solid rgba(255,255,255,.13); border-radius: 50%; right: 7%; top: -158px; box-shadow: 0 0 0 34px rgba(255,255,255,.035), 0 0 0 72px rgba(255,255,255,.03); }
    .hero-tag { display: inline-flex; gap: 7px; align-items: center; padding: 5px 9px; border: 1px solid rgba(255,255,255,.24); border-radius: 20px; background: rgba(255,255,255,.1); font-size: 10px; letter-spacing: .15px; }
    .hero h1 { max-width: 580px; margin-top: 14px; color: white; font-size: clamp(25px, 3.4vw, 34px); }
    .hero p { max-width: 590px; margin: 10px 0 18px; color: rgba(255,255,255,.81); font-size: 13px; }
    .hero .button { border: 0; background: white; color: #294dca; }
    .grid { display: grid; gap: 16px; }
    .stats { grid-template-columns: repeat(4, minmax(0, 1fr)); margin-bottom: 19px; }
    .two-col { grid-template-columns: minmax(0, 1.45fr) minmax(280px, .85fr); }
    .three-col { grid-template-columns: repeat(3, minmax(0, 1fr)); }
    .card { min-width: 0; padding: 19px; border: 1px solid var(--line); border-radius: 12px; background: var(--paper); box-shadow: var(--shadow); }
    .stat-card { min-height: 117px; }
    .stat-top { display: flex; justify-content: space-between; align-items: center; color: var(--muted); font-size: 11px; font-weight: 600; }
    .stat-icon { display: grid; width: 30px; height: 30px; place-items: center; border-radius: 9px; background: var(--blue-soft); color: var(--blue); font-size: 15px; }
    .stat-value { margin-top: 9px; font-size: 25px; line-height: 1; font-weight: 750; letter-spacing: -.7px; }
    .stat-foot { margin-top: 7px; color: #8d98a9; font-size: 10px; }
    .card-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; margin-bottom: 15px; }
    .card-sub { margin-top: 4px; color: var(--muted); font-size: 11px; }
    .link-button { border: 0; padding: 2px 0; background: transparent; color: var(--blue); font-size: 11px; font-weight: 650; }
    .chart { display: block; width: 100%; height: 235px; }
    .chart.short { height: 205px; }
    .cluster-list { display: grid; gap: 12px; }
    .cluster-row { display: flex; justify-content: space-between; gap: 10px; align-items: center; padding: 11px 0; border-bottom: 1px solid #f0f2f6; }
    .cluster-row:last-child { border-bottom: 0; padding-bottom: 0; }
    .cluster-title { display: flex; align-items: center; gap: 9px; font-weight: 650; font-size: 12px; }
    .cluster-description { margin: 4px 0 0 20px; color: var(--muted); font-size: 10px; }
    .cluster-swatch { width: 10px; height: 10px; flex: 0 0 10px; border-radius: 3px; }
    .count { color: #66748a; font-size: 11px; white-space: nowrap; }
    .callout { display: flex; gap: 11px; align-items: flex-start; margin-top: 17px; padding: 13px 15px; border: 1px solid #dfe8ff; border-radius: 9px; background: #f7f9ff; color: #596a87; font-size: 11px; }
    .callout-icon { color: var(--blue); font-weight: 800; }
    .toolbar { display: flex; flex-wrap: wrap; align-items: flex-end; gap: 12px; margin: 14px 0; }
    .field { display: grid; gap: 5px; }
    .field label { color: #58667d; font-size: 11px; font-weight: 650; }
    .field input, .field select {
      min-width: 125px; height: 37px; border: 1px solid #dfe4ec; border-radius: 7px;
      background: white; color: var(--ink); padding: 0 10px; outline: none;
    }
    .field input:focus, .field select:focus { border-color: #829cf2; box-shadow: 0 0 0 3px #edf2ff; }
    .field.grow { flex: 1; }
    .field.grow input { width: 100%; }
    .table-wrap { overflow: auto; border: 1px solid #edf0f5; border-radius: 8px; }
    table { width: 100%; border-collapse: collapse; white-space: nowrap; font-size: 11px; }
    th { padding: 10px 12px; background: #f8f9fc; color: #718097; text-align: left; font-size: 10px; font-weight: 700; }
    td { padding: 9px 12px; border-top: 1px solid #f0f2f6; color: #4b5a70; }
    tbody tr:hover { background: #fafbfe; }
    .table-foot { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-top: 11px; color: var(--muted); font-size: 10px; }
    .pager { display: flex; gap: 6px; }
    .pager button { border: 1px solid var(--line); border-radius: 6px; background: white; padding: 5px 9px; color: #617087; }
    .pager button:disabled { opacity: .4; cursor: default; }
    .badge { display: inline-flex; align-items: center; padding: 4px 8px; border-radius: 20px; font-size: 10px; font-weight: 700; }
    .badge.low { color: var(--green); background: #e9f7f1; }
    .badge.medium { color: var(--amber); background: #fff4e3; }
    .badge.high { color: var(--red); background: #fff0f1; }
    .metric-note { display: flex; flex-wrap: wrap; gap: 18px; padding: 11px 0 0; color: #66748a; font-size: 10px; }
    .metric-note strong { color: var(--ink); font-size: 12px; }
    .legend { display: flex; flex-wrap: wrap; gap: 12px; margin: 10px 0 0; }
    .legend-item { display: inline-flex; gap: 6px; align-items: center; color: #69768a; font-size: 10px; }
    .scatter-controls { display: flex; gap: 8px; }
    .scatter-controls select { max-width: 145px; height: 30px; border: 1px solid var(--line); border-radius: 6px; color: #526179; background: white; font-size: 10px; }
    .chart.scatter { touch-action: none; cursor: grab; }
    .chart.scatter:active { cursor: grabbing; }
    .profile-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); margin-top: 16px; }
    .profile-card { border-top: 3px solid var(--blue); }
    .profile-card h3 { display: flex; justify-content: space-between; gap: 8px; }
    .profile-stat { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; margin: 14px 0 11px; }
    .profile-stat span { display: block; color: var(--muted); font-size: 9px; }
    .profile-stat strong { display: block; margin-top: 2px; font-size: 13px; }
    .profile-desc { min-height: 33px; color: #69768a; font-size: 10px; }
    .prediction-layout { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(300px, .9fr); gap: 17px; }
    .form-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 13px; margin: 20px 0 17px; }
    .form-grid .field input { width: 100%; height: 42px; }
    .help { margin: 4px 0 0; color: #8b96a7; font-size: 9px; }
    .result-placeholder { display: grid; min-height: 240px; place-items: center; padding: 20px; border: 1px dashed #dfe4ed; border-radius: 9px; text-align: center; color: #8b96a7; font-size: 11px; }
    .result-placeholder .result-symbol { display: grid; width: 43px; height: 43px; margin: 0 auto 10px; place-items: center; border-radius: 13px; background: var(--blue-soft); color: var(--blue); font-size: 20px; }
    .result-card { padding: 19px; border: 1px solid #dfe8ff; border-radius: 9px; background: linear-gradient(145deg, #f8faff, #fff); }
    .result-overline { color: var(--blue); font-size: 9px; font-weight: 750; letter-spacing: .9px; text-transform: uppercase; }
    .result-card h3 { margin: 5px 0 10px; font-size: 20px; letter-spacing: -.4px; }
    .result-card p { margin: 14px 0 0; color: #647189; font-size: 11px; }
    .warning { display: none; margin: 12px 0; padding: 10px 12px; border: 1px solid #f4dfb6; border-radius: 7px; background: #fff9ed; color: #8d5c10; font-size: 10px; }
    .warning.show { display: block; }
    .about-grid { grid-template-columns: repeat(2, minmax(0,1fr)); }
    .about-item { display: flex; gap: 12px; padding: 13px 0; border-bottom: 1px solid #f0f2f6; }
    .about-item:last-child { border-bottom: 0; }
    .about-icon { display: grid; width: 31px; height: 31px; flex: 0 0 31px; place-items: center; border-radius: 9px; background: var(--blue-soft); color: var(--blue); }
    .about-item strong { display: block; margin-bottom: 2px; font-size: 11px; }
    .about-item span { display: block; color: var(--muted); font-size: 10px; }
    .notice { margin-bottom: 17px; padding: 11px 14px; border: 1px solid #f0d7b4; border-radius: 8px; background: #fff9ef; color: #835514; font-size: 11px; }
    .notice.error { border-color: #f1c7ce; background: #fff4f5; color: #a63645; }
    .empty { padding: 30px 12px; text-align: center; color: var(--muted); }
    .footer { margin-top: 27px; padding-top: 16px; border-top: 1px solid var(--line); color: #9aa4b2; font-size: 10px; }
    .loading { color: var(--muted); font-size: 12px; }
    @media (max-width: 1000px) {
      .sidebar { width: 218px; flex-basis: 218px; }
      .content { padding-right: 24px; padding-left: 24px; }
      .topbar { padding: 0 24px; }
      .stats { grid-template-columns: repeat(2, minmax(0,1fr)); }
      .two-col { grid-template-columns: 1fr 1fr; }
    }
    @media (max-width: 720px) {
      .shell { display: block; }
      .sidebar { width: auto; min-height: auto; padding: 12px 14px 8px; border-right: 0; border-bottom: 1px solid var(--line); }
      .brand { padding: 0 3px 11px; }
      .brand-mark { width: 34px; height: 34px; }
      .nav-label, .side-note { display: none; }
      .nav { display: flex; overflow-x: auto; gap: 5px; padding-bottom: 2px; }
      .nav button { flex: 0 0 auto; gap: 7px; padding: 8px 9px; font-size: 11px; }
      .nav-icon { width: auto; }
      .topbar { height: 49px; padding: 0 17px; }
      .content { padding: 23px 16px 35px; }
      .two-col, .prediction-layout { grid-template-columns: 1fr; }
      .profile-grid { grid-template-columns: 1fr; }
      .about-grid { grid-template-columns: 1fr; }
      .hero { padding: 24px 21px; }
      .page-head { align-items: flex-start; flex-direction: column; }
      .form-grid { grid-template-columns: 1fr; }
    }
    @media (max-width: 430px) {
      .stats { gap: 10px; }
      .card { padding: 15px; }
      .stat-card { min-height: 105px; }
      .stat-value { font-size: 22px; }
      .top-meta { font-size: 10px; }
    }
  </style>
</head>
<body>
  <div class="shell">
    <aside class="sidebar">
      <div class="brand">
        <div class="brand-mark">G</div>
        <div><div class="brand-name">German Credit</div><div class="brand-sub">Credit segmentation</div></div>
      </div>
      <div class="nav-label">Workspace</div>
      <nav class="nav" aria-label="Navigasi utama">
        <button class="active" data-page="home"><span class="nav-icon">⌂</span>Beranda</button>
        <button data-page="explore"><span class="nav-icon">▤</span>Eksplorasi Data</button>
        <button data-page="clusters"><span class="nav-icon">◉</span>Hasil Clustering</button>
        <button data-page="predict"><span class="nav-icon">⌕</span>Prediksi Nasabah</button>
        <button data-page="about"><span class="nav-icon">ⓘ</span>Tentang</button>
      </nav>
      <div class="side-note"><strong>Metode analisis</strong>K-Means clustering<br>German Credit Dataset</div>
    </aside>
    <main class="main">
      <header class="topbar">
        <div class="crumb">Workspace <span aria-hidden="true">/</span> <strong id="breadcrumb">Beranda</strong></div>
        <div class="top-meta"><span class="status-dot"></span><span id="status">Memuat data</span></div>
      </header>
      <div class="content">
        <div id="notice" class="notice" hidden></div>
        <section id="page"></section>
        <footer class="footer">Segmentasi Risiko Kredit Nasabah Bank Jerman <span id="footer-count"></span></footer>
      </div>
    </main>
  </div>
  <script>
    "use strict";
    const state = { page: "home", data: [], profiles: null, purpose: "", query: "", pageNumber: 1, scatterX: "Age", scatterY: "Credit amount", scatterZ: "Duration", rotateX: -0.38, rotateY: 0.62, dragPoint: null };
    const colors = ["#315be8", "#0e9f91", "#e79a32", "#8756ce", "#dc5c70", "#54a3c7", "#7d9c43", "#d27638"];
    const pageNames = {home:"Beranda", explore:"Eksplorasi Data", clusters:"Hasil Clustering", predict:"Prediksi Nasabah Baru", about:"Tentang"};
    const page = document.getElementById("page");
    const notice = document.getElementById("notice");
    const number = (value, decimals=0) => Number(value || 0).toLocaleString("id-ID", {maximumFractionDigits:decimals, minimumFractionDigits:decimals});
    const esc = value => String(value ?? "").replace(/[&<>"']/g, char => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[char]));
    const riskClass = risk => risk === "Tinggi" ? "high" : risk === "Sedang" ? "medium" : "low";
    const clusterColor = id => colors[Number(id) % colors.length];

    function showNotice(message, isError=false) {
      notice.textContent = message;
      notice.className = isError ? "notice error" : "notice";
      notice.hidden = !message;
    }
    async function request(url, options) {
      const response = await fetch(url, options);
      let body;
      try { body = await response.json(); } catch (_) { body = {}; }
      if (!response.ok) throw new Error(body.detail || "Permintaan gagal. Silakan coba kembali.");
      return body;
    }
    function setPage(name) {
      if (!pageNames[name]) return;
      state.page = name;
      document.getElementById("breadcrumb").textContent = pageNames[name];
      document.querySelectorAll(".nav button").forEach(button => button.classList.toggle("active", button.dataset.page === name));
      render();
      window.scrollTo({top:0, behavior:"smooth"});
    }
    function profileRows() {
      return state.profiles?.clusters || [];
    }
    function statCard(label, value, foot, icon) {
      return `<article class="card stat-card"><div class="stat-top"><span>${label}</span><span class="stat-icon">${icon}</span></div><div class="stat-value">${value}</div><div class="stat-foot">${foot}</div></article>`;
    }
    function clusterRows() {
      return profileRows().map(item => `<div class="cluster-row">
        <div><div class="cluster-title"><span class="cluster-swatch" style="background:${clusterColor(item.cluster_id)}"></span>${esc(item.name)}</div>
        <div class="cluster-description">Cluster ${item.cluster_id} · risiko ${esc(item.risk_level)}</div></div>
        <span class="count">${number(item.size)} nasabah</span>
      </div>`).join("");
    }
    function renderHome() {
      const profiles = profileRows();
      const silhouette = state.profiles?.kmeans_silhouette;
      page.innerHTML = `
        <div class="hero">
          <span class="hero-tag"><span>✦</span> Analitik kredit · K-Means</span>
          <h1>Memahami segmen nasabah dengan lebih jelas.</h1>
          <p>Eksplorasi pola kredit berdasarkan usia, jumlah pinjaman, dan durasi. Hasil pengelompokan mendukung analisis, bukan menggantikan keputusan kredit.</p>
          <button class="button" data-go="explore">Jelajahi data <span aria-hidden="true">→</span></button>
        </div>
        <div class="grid stats">
          ${statCard("Total observasi", number(state.data.length), "Catatan dalam dataset", "▤")}
          ${statCard("Jumlah cluster", number(state.profiles?.selected_k), "K terpilih dari evaluasi metrik", "◉")}
          ${statCard("Silhouette K-Means", silhouette == null ? "—" : number(silhouette,3), "Semakin tinggi, semakin kompak", "⌁")}
          ${statCard("Silhouette Ward", state.profiles?.ward_silhouette == null ? "—" : number(state.profiles.ward_silhouette,3), "Pembanding hierarchical Ward", "⌘")}
        </div>
        <div class="grid two-col">
          <article class="card">
            <div class="card-head"><div><h2>Profil segmen</h2><div class="card-sub">Ringkasan karakteristik kelompok nasabah</div></div><button class="link-button" data-go="clusters">Lihat analisis →</button></div>
            <div class="cluster-list">${profiles.length ? clusterRows() : '<div class="empty">Profil cluster belum tersedia.</div>'}</div>
            <div class="callout"><span class="callout-icon">i</span><span>Tingkat risiko mengikuti aturan eksplisit pada profil cluster. Pengelompokan ini bersifat eksploratif dan bukan penilaian kelayakan kredit individual.</span></div>
          </article>
          <article class="card">
            <div class="card-head"><div><h2>Distribusi jumlah kredit</h2><div class="card-sub">Nilai kredit dalam DM</div></div></div>
            <canvas id="home-chart" class="chart short" aria-label="Grafik distribusi kredit"></canvas>
          </article>
        </div>`;
      drawHistogram("home-chart", state.data.map(row => Number(row["Credit amount"])), 12, "#315be8");
    }
    function filteredData() {
      const search = state.query.trim().toLowerCase();
      return state.data.filter(row => {
        const purposeMatch = !state.purpose || row.Purpose === state.purpose;
        const searchMatch = !search || [row.Purpose,row.Housing,row.Sex,row["Saving accounts"],row["Checking account"]].some(value => String(value || "").toLowerCase().includes(search));
        return purposeMatch && searchMatch;
      });
    }
    function renderExplore() {
      const rows = filteredData();
      const pageSize = 12;
      const pageCount = Math.max(1, Math.ceil(rows.length / pageSize));
      state.pageNumber = Math.min(state.pageNumber, pageCount);
      const start = (state.pageNumber - 1) * pageSize;
      const shown = rows.slice(start, start + pageSize);
      const purposes = [...new Set(state.data.map(row => row.Purpose).filter(Boolean))].sort();
      const averages = ["Age","Credit amount","Duration"].map(key => {
        const value = state.data.reduce((sum,row) => sum + Number(row[key] || 0),0) / Math.max(state.data.length,1);
        return `<div><span>${key === "Credit amount" ? "Rata-rata kredit" : key === "Duration" ? "Rata-rata durasi" : "Rata-rata usia"}</span><strong>${number(value, key==="Age"?1:0)}${key==="Age"?" th":key==="Duration"?" bln":" DM"}</strong></div>`;
      }).join("");
      page.innerHTML = `
        <div class="page-head"><div><div class="eyebrow">Data workspace</div><h1>Eksplorasi Data</h1><p class="lead">Tinjau dataset German Credit, filter tujuan pinjaman, dan amati sebaran fitur utama.</p></div></div>
        <div class="grid three-col" style="margin-bottom:16px">
          <article class="card"><div class="card-sub">Jumlah observasi</div><div class="stat-value">${number(state.data.length)}</div><div class="stat-foot">baris data dimuat</div></article>
          <article class="card"><div class="card-sub">Rata-rata fitur</div><div class="profile-stat">${averages}</div></article>
          <article class="card"><div class="card-sub">Missing value kategori</div><div style="margin-top:12px;font-size:12px;font-weight:650">Ditandai sebagai <span class="badge medium">unknown</span></div><div class="stat-foot">Saving accounts · Checking account</div></article>
        </div>
        <div class="grid two-col" style="margin-bottom:16px">
          <article class="card"><div class="card-head"><div><h2>Distribusi fitur</h2><div class="card-sub">Pilih variabel untuk melihat frekuensi nilai</div></div></div>
            <div class="toolbar" style="margin-top:0"><div class="field"><label for="hist-feature">Variabel</label><select id="hist-feature"><option>Age</option><option>Credit amount</option><option>Duration</option></select></div></div>
            <canvas id="explore-chart" class="chart short"></canvas>
          </article>
          <article class="card"><div class="card-head"><div><h2>Ringkasan statistik</h2><div class="card-sub">Nilai min, median, rata-rata, dan maks</div></div></div><div id="summary-stats"></div></article>
        </div>
        <article class="card">
          <div class="card-head"><div><h2>Pratinjau dataset</h2><div class="card-sub">Menampilkan ${number(rows.length)} baris sesuai filter</div></div></div>
          <div class="toolbar">
            <div class="field"><label for="purpose-filter">Tujuan kredit</label><select id="purpose-filter"><option value="">Semua tujuan</option>${purposes.map(value=>`<option value="${esc(value)}" ${value===state.purpose?"selected":""}>${esc(value)}</option>`).join("")}</select></div>
            <div class="field grow"><label for="data-search">Cari kategori</label><input id="data-search" value="${esc(state.query)}" placeholder="Cari tujuan, jenis kelamin, status hunian..."></div>
          </div>
          <div class="table-wrap"><table><thead><tr><th>Usia</th><th>Jenis kelamin</th><th>Pekerjaan</th><th>Hunian</th><th>Tabungan</th><th>Akun berjalan</th><th>Kredit (DM)</th><th>Durasi (bulan)</th><th>Tujuan</th></tr></thead>
          <tbody>${shown.length ? shown.map(row=>`<tr><td>${number(row.Age)}</td><td>${esc(row.Sex)}</td><td>${esc(row.Job)}</td><td>${esc(row.Housing)}</td><td>${esc(row["Saving accounts"])}</td><td>${esc(row["Checking account"])}</td><td>${number(row["Credit amount"])}</td><td>${number(row.Duration)}</td><td>${esc(row.Purpose)}</td></tr>`).join("") : '<tr><td colspan="9" class="empty">Tidak ada baris yang cocok.</td></tr>'}</tbody></table></div>
          <div class="table-foot"><span>Halaman ${state.pageNumber} dari ${pageCount}</span><div class="pager"><button data-page-back ${state.pageNumber<=1?"disabled":""}>Sebelumnya</button><button data-page-next ${state.pageNumber>=pageCount?"disabled":""}>Berikutnya</button></div></div>
        </article>`;
      drawHistogram("explore-chart", state.data.map(row => Number(row[document.getElementById("hist-feature")?.value || "Age"])), 16, "#0e9f91");
      renderSummary(document.getElementById("hist-feature")?.value || "Age");
    }
    function renderSummary(key) {
      const values = state.data.map(row => Number(row[key])).filter(Number.isFinite).sort((a,b)=>a-b);
      const mean = values.reduce((a,b)=>a+b,0)/Math.max(values.length,1);
      const median = values.length ? values[Math.floor(values.length/2)] : 0;
      const items = [["Rata-rata",mean],["Median",median],["Minimum",values[0]||0],["Maksimum",values[values.length-1]||0]];
      const node = document.getElementById("summary-stats");
      if (node) node.innerHTML = `<div class="profile-stat">${items.map(([label,value])=>`<div><span>${label}</span><strong>${number(value,key==="Age"?1:0)}${key==="Age"?" th":key==="Duration"?" bln":" DM"}</strong></div>`).join("")}</div>`;
    }
    function renderClusters() {
      const metrics = state.profiles?.metrics || [];
      const profiles = profileRows();
      const options = ["Age","Credit amount","Duration"];
      page.innerHTML = `
        <div class="page-head"><div><div class="eyebrow">Model analytics</div><h1>Hasil Clustering</h1><p class="lead">Evaluasi K-Means dan profil segmen menggunakan tiga fitur utama yang telah ditransformasi.</p></div><span class="badge low">K terpilih: ${number(state.profiles?.selected_k)}</span></div>
        <div class="grid two-col" style="margin-bottom:16px">
          <article class="card"><div class="card-head"><div><h2>Elbow method</h2><div class="card-sub">Inertia untuk K = 2 sampai 8</div></div></div><canvas id="inertia-chart" class="chart"></canvas></article>
          <article class="card"><div class="card-head"><div><h2>Evaluasi kualitas cluster</h2><div class="card-sub">Silhouette lebih tinggi · Davies-Bouldin lebih rendah</div></div></div><canvas id="quality-chart" class="chart"></canvas>
            <div class="metric-note"><span>Silhouette K-Means<br><strong>${number(state.profiles?.kmeans_silhouette,3)}</strong></span><span>Silhouette Ward<br><strong>${number(state.profiles?.ward_silhouette,3)}</strong></span></div>
          </article>
        </div>
        <article class="card">
        <div class="card-head"><div><h2>Peta sebaran nasabah</h2><div class="card-sub">Visualisasi 3D interaktif · seret grafik untuk memutar</div></div>
          <div class="scatter-controls"><select id="scatter-x" aria-label="Sumbu X">${options.map(value=>`<option ${value===state.scatterX?"selected":""}>${value}</option>`).join("")}</select><select id="scatter-y" aria-label="Sumbu Y">${options.map(value=>`<option ${value===state.scatterY?"selected":""}>${value}</option>`).join("")}</select><select id="scatter-z" aria-label="Sumbu Z">${options.map(value=>`<option ${value===state.scatterZ?"selected":""}>${value}</option>`).join("")}</select></div>
          </div>
        <canvas id="scatter-chart" class="chart scatter" aria-label="Grafik sebaran 3D interaktif"></canvas><div class="legend">${profiles.map(item=>`<span class="legend-item"><span class="cluster-swatch" style="background:${clusterColor(item.cluster_id)}"></span>Cluster ${item.cluster_id} · ${esc(item.name)}</span>`).join("")}</div>
        </article>
        <div class="grid profile-grid">${profiles.map(item=>`<article class="card profile-card" style="border-top-color:${clusterColor(item.cluster_id)}">
          <h3><span>${esc(item.name)}</span><span class="badge ${riskClass(item.risk_level)}">${esc(item.risk_level)}</span></h3>
          <div class="profile-stat"><div><span>Jumlah nasabah</span><strong>${number(item.size)}</strong></div><div><span>Rata-rata usia</span><strong>${number(item.age_mean,1)} th</strong></div>
          <div><span>Rata-rata kredit</span><strong>${number(item.credit_amount_mean)} DM</strong></div><div><span>Durasi rata-rata</span><strong>${number(item.duration_mean,1)} bln</strong></div></div>
          <div class="profile-desc">${esc(item.summary)}</div></article>`).join("")}</div>
        <div class="callout"><span class="callout-icon">i</span><span><strong>Aturan pelabelan:</strong> ${esc(state.profiles?.risk_rule || "Profil risiko diturunkan dari rata-rata jumlah kredit dan durasi cluster.")}</span></div>`;
      drawLineChart("inertia-chart", [{name:"Inertia",values:metrics.map(item=>item.inertia),color:"#315be8"}], metrics.map(item=>item.k));
      drawLineChart("quality-chart", [
        {name:"Silhouette",values:metrics.map(item=>item.silhouette),color:"#0e9f91"},
        {name:"Davies-Bouldin",values:metrics.map(item=>item.davies_bouldin),color:"#e79a32"}
      ], metrics.map(item=>item.k));
      drawScatter();
    }
    function renderPredict() {
      page.innerHTML = `
        <div class="page-head"><div><div class="eyebrow">Customer scoring</div><h1>Prediksi Nasabah Baru</h1><p class="lead">Temukan cluster terdekat berdasarkan model K-Means yang telah dilatih.</p></div></div>
        <div class="prediction-layout">
          <article class="card"><div class="card-head"><div><h2>Karakteristik nasabah</h2><div class="card-sub">Masukkan tiga fitur yang digunakan model</div></div></div>
            <form id="predict-form">
              <div class="form-grid">
                <div class="field"><label for="customer-age">Usia (tahun)</label><input id="customer-age" name="age" type="number" min="18" max="100" step="1" value="35" required><p class="help">Rentang dataset: 19–75</p></div>
                <div class="field"><label for="customer-credit">Jumlah kredit (DM)</label><input id="customer-credit" name="credit_amount" type="number" min="0" max="100000" step="1" value="3000" required><p class="help">Rentang dataset: 250–18.424 DM</p></div>
                <div class="field"><label for="customer-duration">Durasi (bulan)</label><input id="customer-duration" name="duration" type="number" min="1" max="120" step="1" value="24" required><p class="help">Rentang dataset: 4–72 bulan</p></div>
              </div>
              <div id="range-warning" class="warning"></div>
              <button id="predict-button" class="button primary" type="submit">Analisis segmen <span aria-hidden="true">→</span></button>
            </form>
            <div class="callout"><span class="callout-icon">i</span><span>Nilai di luar rentang dataset tetap dapat dihitung dalam batas input yang diizinkan, tetapi hasilnya perlu ditafsirkan dengan hati-hati.</span></div>
          </article>
          <article class="card"><div class="card-head"><div><h2>Hasil analisis</h2><div class="card-sub">Cluster, label karakteristik, dan aturan risiko</div></div></div>
            <div id="prediction-result" class="result-placeholder"><div><div class="result-symbol">⌕</div>Isi karakteristik nasabah lalu pilih <strong>Analisis segmen</strong>.</div></div>
          </article>
        </div>`;
    }
    function renderAbout() {
      page.innerHTML = `
        <div class="page-head"><div><div class="eyebrow">Project information</div><h1>Tentang Proyek</h1><p class="lead">Informasi dataset, pendekatan pemodelan, dan batas interpretasi hasil.</p></div></div>
        <div class="grid about-grid">
          <article class="card"><div class="card-head"><div><h2>Ringkasan</h2><div class="card-sub">Segmentasi risiko kredit nasabah bank Jerman</div></div></div>
            <div class="about-item"><span class="about-icon">▤</span><div><strong>Dataset German Credit</strong><span>${number(state.data.length)} observasi dengan atribut demografis dan pinjaman.</span></div></div>
            <div class="about-item"><span class="about-icon">◉</span><div><strong>Metode K-Means</strong><span>Clustering tanpa supervisi pada usia, jumlah kredit, dan durasi.</span></div></div>
            <div class="about-item"><span class="about-icon">⌁</span><div><strong>Transformasi fitur</strong><span>Log1p untuk jumlah kredit dan durasi, lalu StandardScaler.</span></div></div>
            <div class="about-item"><span class="about-icon">✓</span><div><strong>Evaluasi model</strong><span>Inertia, Silhouette Score, Davies-Bouldin, dan pembanding Ward.</span></div></div>
          </article>
          <article class="card"><div class="card-head"><div><h2>Panduan interpretasi</h2><div class="card-sub">Pahami konteks sebelum menggunakan hasil</div></div></div>
            <div class="about-item"><span class="about-icon">i</span><div><strong>Segmentasi, bukan keputusan</strong><span>Cluster dan label risiko merupakan ringkasan eksploratif atas pola data, bukan keputusan kredit individual.</span></div></div>
            <div class="about-item"><span class="about-icon">↔</span><div><strong>Satuan dan nilai</strong><span>Durasi pinjaman dinyatakan dalam bulan. Jumlah kredit mengikuti satuan DM pada dataset.</span></div></div>
            <div class="about-item"><span class="about-icon">◎</span><div><strong>Pembuat</strong><span>Sahrul Hidayat · UTS Pembelajaran Mesin</span></div></div>
          </article>
        </div>`;
    }
    function drawHistogram(id, values, bins, color) {
      const canvas = document.getElementById(id);
      if (!canvas || !values.length) return;
      const ctx = prepareCanvas(canvas);
      const width = canvas.clientWidth, height = canvas.clientHeight;
      const margin = {left:38,right:8,top:10,bottom:29};
      const chartW = width-margin.left-margin.right, chartH = height-margin.top-margin.bottom;
      const min = Math.min(...values), max = Math.max(...values);
      const span = max-min || 1, counts = Array(bins).fill(0);
      values.forEach(value => counts[Math.min(bins-1,Math.floor((value-min)/span*bins))]++);
      const maxCount = Math.max(...counts,1);
      drawAxes(ctx,width,height,margin,chartW,chartH,maxCount);
      const gap=3, barW=chartW/bins;
      counts.forEach((count,index)=>{
        const barH=count/maxCount*chartH;
        ctx.fillStyle=color; ctx.globalAlpha=.78;
        ctx.beginPath(); roundedRect(ctx,margin.left+index*barW+gap/2,margin.top+chartH-barH,Math.max(1,barW-gap),barH,3); ctx.fill();
      });
      ctx.globalAlpha=1;
      labelText(ctx,number(min),margin.left,height-8,"left");
      labelText(ctx,number(max),width-margin.right,height-8,"right");
    }
    function drawLineChart(id, series, labels) {
      const canvas=document.getElementById(id);
      if(!canvas||!series.length||!series[0].values.length)return;
      const ctx=prepareCanvas(canvas),width=canvas.clientWidth,height=canvas.clientHeight;
      const margin={left:43,right:10,top:12,bottom:28},chartW=width-margin.left-margin.right,chartH=height-margin.top-margin.bottom;
      const all=series.flatMap(item=>item.values).filter(Number.isFinite);
      const min=Math.min(0,...all),max=Math.max(...all),span=max-min||1;
      drawAxes(ctx,width,height,margin,chartW,chartH,max);
      series.forEach(item=>{
        ctx.beginPath(); ctx.strokeStyle=item.color; ctx.lineWidth=2.2;
        item.values.forEach((value,index)=>{
          const x=margin.left+(labels.length<=1?0:index/(labels.length-1))*chartW;
          const y=margin.top+chartH-((value-min)/span)*chartH;
          index===0?ctx.moveTo(x,y):ctx.lineTo(x,y);
        }); ctx.stroke();
        item.values.forEach((value,index)=>{
          const x=margin.left+(labels.length<=1?0:index/(labels.length-1))*chartW;
          const y=margin.top+chartH-((value-min)/span)*chartH;
          ctx.beginPath();ctx.fillStyle="#fff";ctx.arc(x,y,3.2,0,Math.PI*2);ctx.fill();ctx.strokeStyle=item.color;ctx.lineWidth=2;ctx.stroke();
        });
      });
      labels.forEach((value,index)=>{const x=margin.left+(labels.length<=1?0:index/(labels.length-1))*chartW;labelText(ctx,String(value),x,height-8,"center");});
    }
    function drawScatter() {
      const canvas=document.getElementById("scatter-chart");
      if(!canvas)return;
      const ctx=prepareCanvas(canvas),width=canvas.clientWidth,height=canvas.clientHeight;
      const xKey=document.getElementById("scatter-x")?.value||state.scatterX;
      const yKey=document.getElementById("scatter-y")?.value||state.scatterY;
      const zKey=document.getElementById("scatter-z")?.value||state.scatterZ;
      const margin={left:44,right:16,top:16,bottom:27},chartW=width-margin.left-margin.right,chartH=height-margin.top-margin.bottom;
      const points=state.data.map(row=>({x:Number(row[xKey]),y:Number(row[yKey]),z:Number(row[zKey]),cluster:Number(row.cluster_id)})).filter(point=>Number.isFinite(point.x)&&Number.isFinite(point.y)&&Number.isFinite(point.z));
      if(!points.length)return;
      const limits={};
      [[xKey,"x"],[yKey,"y"],[zKey,"z"]].forEach(([key,axis])=>{
        const values=points.map(point=>point[axis]);
        limits[axis]={min:Math.min(...values),max:Math.max(...values)};
        limits[axis].span=limits[axis].max-limits[axis].min||1;
      });
      const project=(x,y,z)=>{
        const cosY=Math.cos(state.rotateY),sinY=Math.sin(state.rotateY);
        const rotatedX=x*cosY-z*sinY,rotatedZ=x*sinY+z*cosY;
        const cosX=Math.cos(state.rotateX),sinX=Math.sin(state.rotateX);
        const rotatedY=y*cosX-rotatedZ*sinX,depth=y*sinX+rotatedZ*cosX;
        const perspective=3.7/(3.7+depth);
        return {x:margin.left+chartW/2+rotatedX*perspective*chartW*.42,y:margin.top+chartH/2-rotatedY*perspective*chartH*.42,depth};
      };
      const unit=(axis,value)=>((value-limits[axis].min)/limits[axis].span)*2-1;
      const axisOrigin=project(-1,-1,-1);
      const axisEnds=[
        {label:xKey,point:project(1,-1,-1),color:"#8795aa"},
        {label:yKey,point:project(-1,1,-1),color:"#8795aa"},
        {label:zKey,point:project(-1,-1,1),color:"#8795aa"}
      ];
      ctx.lineWidth=1;
      axisEnds.forEach(axis=>{
        ctx.beginPath();ctx.strokeStyle="#cbd3df";ctx.moveTo(axisOrigin.x,axisOrigin.y);ctx.lineTo(axis.point.x,axis.point.y);ctx.stroke();
        labelText(ctx,axis.label,axis.point.x,axis.point.y-6,"center");
      });
      points.map(point=>{
        const position=project(unit("x",point.x),unit("y",point.y),unit("z",point.z));
        return {...position,cluster:point.cluster};
      }).sort((a,b)=>a.depth-b.depth).forEach(point=>{
        ctx.beginPath();ctx.fillStyle=clusterColor(point.cluster);ctx.globalAlpha=.72;ctx.arc(point.x,point.y,3.1,0,Math.PI*2);ctx.fill();
      });
      ctx.globalAlpha=1;
    }
    function prepareCanvas(canvas) {
      const ratio=window.devicePixelRatio||1,width=Math.max(canvas.clientWidth,260),height=Math.max(canvas.clientHeight,150);
      canvas.width=Math.floor(width*ratio);canvas.height=Math.floor(height*ratio);
      const ctx=canvas.getContext("2d");ctx.setTransform(ratio,0,0,ratio,0,0);ctx.clearRect(0,0,width,height);return ctx;
    }
    function drawAxes(ctx,width,height,margin,chartW,chartH,maxValue) {
      ctx.font="10px system-ui, sans-serif";ctx.lineWidth=1;
      for(let index=0;index<=4;index++){
        const y=margin.top+chartH-index/4*chartH;
        ctx.strokeStyle="#edf0f5";ctx.beginPath();ctx.moveTo(margin.left,y);ctx.lineTo(width-margin.right,y);ctx.stroke();
        labelText(ctx,number(maxValue*index/4),margin.left-7,y+3,"right");
      }
      ctx.strokeStyle="#dce2eb";ctx.beginPath();ctx.moveTo(margin.left,margin.top);ctx.lineTo(margin.left,margin.top+chartH);ctx.lineTo(width-margin.right,margin.top+chartH);ctx.stroke();
    }
    function labelText(ctx,text,x,y,align) { ctx.fillStyle="#8792a3";ctx.font="9px system-ui, sans-serif";ctx.textAlign=align;ctx.fillText(text,x,y); }
    function roundedRect(ctx,x,y,width,height,radius) {
      const r=Math.min(radius,width/2,height/2);ctx.beginPath();ctx.moveTo(x+r,y);ctx.arcTo(x+width,y,x+width,y+height,r);ctx.arcTo(x+width,y+height,x,y+height,r);ctx.arcTo(x,y+height,x,y,r);ctx.arcTo(x,y,x+width,y,r);ctx.closePath();
    }
    function render() {
      if (!state.data.length || !state.profiles) {
        page.innerHTML='<div class="card"><div class="loading">Menyiapkan dashboard…</div></div>';
        return;
      }
      if(state.page==="home")renderHome();
      else if(state.page==="explore")renderExplore();
      else if(state.page==="clusters")renderClusters();
      else if(state.page==="predict")renderPredict();
      else renderAbout();
    }
    document.addEventListener("click",event=>{
      const nav=event.target.closest("[data-page]");
      if(nav){setPage(nav.dataset.page);return;}
      const go=event.target.closest("[data-go]");
      if(go){setPage(go.dataset.go);return;}
      if(event.target.closest("[data-page-back]")){state.pageNumber=Math.max(1,state.pageNumber-1);renderExplore();return;}
      if(event.target.closest("[data-page-next]")){state.pageNumber+=1;renderExplore();}
    });
    document.addEventListener("pointerdown",event=>{
      if(event.target.id!=="scatter-chart")return;
      state.dragPoint={x:event.clientX,y:event.clientY};
      event.target.setPointerCapture(event.pointerId);
    });
    document.addEventListener("pointermove",event=>{
      if(!state.dragPoint||event.target.id!=="scatter-chart")return;
      const deltaX=event.clientX-state.dragPoint.x,deltaY=event.clientY-state.dragPoint.y;
      state.rotateY+=deltaX*.009;state.rotateX=Math.max(-1.35,Math.min(1.35,state.rotateX+deltaY*.009));
      state.dragPoint={x:event.clientX,y:event.clientY};drawScatter();
    });
    document.addEventListener("pointerup",event=>{
      if(event.target.id==="scatter-chart")state.dragPoint=null;
    });
    document.addEventListener("change",event=>{
      if(event.target.id==="purpose-filter"){state.purpose=event.target.value;state.pageNumber=1;renderExplore();}
      if(event.target.id==="hist-feature"){drawHistogram("explore-chart",state.data.map(row=>Number(row[event.target.value])),16,"#0e9f91");renderSummary(event.target.value);}
      if(event.target.id==="scatter-x"){state.scatterX=event.target.value;drawScatter();}
      if(event.target.id==="scatter-y"){state.scatterY=event.target.value;drawScatter();}
      if(event.target.id==="scatter-z"){state.scatterZ=event.target.value;drawScatter();}
    });
    let searchTimer;
    document.addEventListener("input",event=>{
      if(event.target.id==="data-search"){
        state.query=event.target.value;state.pageNumber=1;
        const cursor=event.target.selectionStart;
        clearTimeout(searchTimer);searchTimer=setTimeout(()=>{
          renderExplore();
          const search=document.getElementById("data-search");
          if(search){search.focus();search.setSelectionRange(cursor,cursor);}
        },120);
      }
      if(["customer-age","customer-credit","customer-duration"].includes(event.target.id))showRangeWarning();
    });
    function showRangeWarning() {
      const warning=document.getElementById("range-warning");if(!warning)return;
      const age=Number(document.getElementById("customer-age").value),credit=Number(document.getElementById("customer-credit").value),duration=Number(document.getElementById("customer-duration").value);
      const messages=[];
      if(age<19||age>75)messages.push("Usia di luar rentang dataset (19–75 tahun).");
      if(credit<250||credit>18424)messages.push("Jumlah kredit di luar rentang dataset (250–18.424 DM).");
      if(duration<4||duration>72)messages.push("Durasi di luar rentang dataset (4–72 bulan).");
      warning.textContent=messages.join(" ");warning.classList.toggle("show",messages.length>0);
    }
    document.addEventListener("submit",async event=>{
      if(event.target.id!=="predict-form")return;
      event.preventDefault();
      const button=document.getElementById("predict-button"),result=document.getElementById("prediction-result");
      button.disabled=true;button.textContent="Menghitung…";
      result.className="result-placeholder";result.textContent="Model sedang menghitung segmen nasabah…";
      try{
        const payload={
          age:Number(document.getElementById("customer-age").value),
          credit_amount:Number(document.getElementById("customer-credit").value),
          duration:Number(document.getElementById("customer-duration").value)
        };
        const answer=await request("/api/predict",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
        result.className="result-card";
        result.innerHTML=`<div class="result-overline">Hasil segmentasi · Cluster ${number(answer.cluster_id)}</div><h3>${esc(answer.name)}</h3><span class="badge ${riskClass(answer.risk_level)}">Risiko ${esc(answer.risk_level)}</span><p>${esc(answer.summary)}</p>`;
      }catch(error){result.className="notice error";result.textContent=error.message||"Prediksi tidak berhasil. Periksa input dan coba lagi.";}
      finally{button.disabled=false;button.innerHTML='Analisis segmen <span aria-hidden="true">→</span>';}
    });
    window.addEventListener("resize",()=>{clearTimeout(window._resizeTimer);window._resizeTimer=setTimeout(()=>{if(state.page==="home")drawHistogram("home-chart",state.data.map(row=>Number(row["Credit amount"])),12,"#315be8");if(state.page==="explore")drawHistogram("explore-chart",state.data.map(row=>Number(row[document.getElementById("hist-feature")?.value||"Age"])),16,"#0e9f91");if(state.page==="clusters"){drawLineChart("inertia-chart",[{name:"Inertia",values:(state.profiles?.metrics||[]).map(item=>item.inertia),color:"#315be8"}],(state.profiles?.metrics||[]).map(item=>item.k));drawLineChart("quality-chart",[{name:"Silhouette",values:(state.profiles?.metrics||[]).map(item=>item.silhouette),color:"#0e9f91"},{name:"Davies-Bouldin",values:(state.profiles?.metrics||[]).map(item=>item.davies_bouldin),color:"#e79a32"}],(state.profiles?.metrics||[]).map(item=>item.k));drawScatter();}},150);});
    async function initialize(){
      try{
        const [data,profiles]=await Promise.all([request("/api/data"),request("/api/profile")]);
        state.data=data.records||[];state.profiles=profiles;
        document.getElementById("status").textContent="Data siap";
        document.getElementById("footer-count").textContent=`· ${number(state.data.length)} observasi`;
        showNotice("");
        render();
      }catch(error){
        document.getElementById("status").textContent="Data belum tersedia";
        showNotice(`Dashboard belum dapat memuat data: ${error.message}`,true);
        page.innerHTML='<div class="card"><h2>Data belum dapat dimuat</h2><p class="lead">Periksa koneksi atau coba muat ulang halaman. Jika masalah berlanjut, hubungi pengelola aplikasi.</p><button class="button primary" onclick="window.location.reload()">Coba lagi</button></div>';
      }
    }
    initialize();
  </script>
</body>
</html>"""
