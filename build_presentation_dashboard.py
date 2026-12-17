import json

# Read sample GeoJSON
with open('presentation_sample.json', 'r') as f:
    sample_geojson = json.load(f)

sample_json_str = json.dumps(sample_geojson)

# Standalone CSS string (kept outside f-string to avoid backslash/brace escaping conflicts)
INLINE_CSS = '''
    * { box-sizing: border-box; }
    body {
      margin: 0;
      background-color: #0b0f17;
      color: #e2e8f0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }
    .hidden { display: none !important; }
    .flex { display: flex; }
    .flex-col { flex-direction: column; }
    .flex-wrap { flex-wrap: wrap; }
    .items-center { align-items: center; }
    .items-baseline { align-items: baseline; }
    .justify-between { justify-content: space-between; }
    .justify-end { justify-content: flex-end; }
    .gap-1 { gap: 0.25rem; }
    .gap-2 { gap: 0.5rem; }
    .gap-3 { gap: 0.75rem; }
    .gap-4 { gap: 1rem; }
    .gap-6 { gap: 1.5rem; }
    .gap-8 { gap: 2rem; }
    .space-y-4 > * + * { margin-top: 1rem; }
    .space-y-6 > * + * { margin-top: 1.5rem; }
    .grid { display: grid; }
    .grid-cols-1 { grid-template-columns: repeat(1, minmax(0, 1fr)); }
    .grid-cols-2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .grid-cols-4 { grid-template-columns: repeat(4, minmax(0, 1fr)); }
    @media (min-width: 768px) {
      .md\\:flex-row { flex-direction: row; }
      .md\\:items-center { align-items: center; }
      .md\\:grid-cols-2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .md\\:grid-cols-4 { grid-template-columns: repeat(4, minmax(0, 1fr)); }
      .md\\:p-6 { padding: 1.5rem; }
      .md\\:text-3xl { font-size: 1.875rem; line-height: 2.25rem; }
    }
    @media (min-width: 1024px) {
      .lg\\:grid-cols-4 { grid-template-columns: repeat(4, minmax(0, 1fr)); }
    }
    .max-w-7xl { max-width: 80rem; margin-left: auto; margin-right: auto; }
    .w-full { width: 100%; }
    .min-h-screen { min-height: 100vh; }
    .p-1 { padding: 0.25rem; }
    .p-2 { padding: 0.5rem; }
    .p-3 { padding: 0.75rem; }
    .p-4 { padding: 1rem; }
    .p-5 { padding: 1.25rem; }
    .p-6 { padding: 1.5rem; }
    .px-2 { padding-left: 0.5rem; padding-right: 0.5rem; }
    .px-2\\.5 { padding-left: 0.625rem; padding-right: 0.625rem; }
    .px-3 { padding-left: 0.75rem; padding-right: 0.75rem; }
    .px-3\\.5 { padding-left: 0.875rem; padding-right: 0.875rem; }
    .px-4 { padding-left: 1rem; padding-right: 1rem; }
    .py-0\\.5 { padding-top: 0.125rem; padding-bottom: 0.125rem; }
    .py-1 { padding-top: 0.25rem; padding-bottom: 0.25rem; }
    .py-1\\.5 { padding-top: 0.375rem; padding-bottom: 0.375rem; }
    .py-2 { padding-top: 0.5rem; padding-bottom: 0.5rem; }
    .py-3 { padding-top: 0.75rem; padding-bottom: 0.75rem; }
    .pb-3 { padding-bottom: 0.75rem; }
    .pb-4 { padding-bottom: 1rem; }
    .pb-5 { padding-bottom: 1.25rem; }
    .pb-8 { padding-bottom: 2rem; }
    .pt-1 { padding-top: 0.25rem; }
    .pt-4 { padding-top: 1rem; }
    .mb-1 { margin-bottom: 0.25rem; }
    .mb-2 { margin-bottom: 0.5rem; }
    .mb-3 { margin-bottom: 0.75rem; }
    .mb-4 { margin-bottom: 1rem; }
    .mb-6 { margin-bottom: 1.5rem; }
    .mt-0\\.5 { margin-top: 0.125rem; }
    .mt-1 { margin-top: 0.25rem; }
    .mt-2 { margin-top: 0.5rem; }
    .mt-3 { margin-top: 0.75rem; }
    .mt-4 { margin-top: 1rem; }
    .mt-6 { margin-top: 1.5rem; }
    .mt-8 { margin-top: 2rem; }
    .rounded { border-radius: 0.25rem; }
    .rounded-lg { border-radius: 0.5rem; }
    .rounded-xl { border-radius: 0.75rem; }
    .rounded-2xl { border-radius: 1rem; }
    .rounded-full { border-radius: 9999px; }
    .border { border-width: 1px; border-style: solid; }
    .border-b { border-bottom-width: 1px; border-bottom-style: solid; }
    .border-t { border-top-width: 1px; border-top-style: solid; }
    .border-b-2 { border-bottom-width: 2px; border-bottom-style: solid; }
    .border-slate-800 { border-color: #1e293b; }
    .border-slate-700 { border-color: #334155; }
    .border-slate-700\\/80 { border-color: rgba(51,65,85,0.8); }
    .border-slate-800\\/80 { border-color: rgba(30,41,59,0.8); }
    .border-cyan-400 { border-color: #22d3ee; }
    .border-cyan-500\\/20 { border-color: rgba(6,182,212,0.2); }
    .border-emerald-500\\/20 { border-color: rgba(16,185,129,0.2); }
    .border-purple-500\\/20 { border-color: rgba(168,85,247,0.2); }
    .border-blue-500\\/20 { border-color: rgba(59,130,246,0.2); }
    .border-transparent { border-color: transparent; }
    .bg-\\[\\#0b0f17\\] { background-color: #0b0f17; }
    .bg-slate-950 { background-color: #020617; }
    .bg-slate-900 { background-color: #0f172a; }
    .bg-slate-900\\/50 { background-color: rgba(15,23,42,0.5); }
    .bg-slate-800 { background-color: #1e293b; }
    .bg-slate-800\\/50 { background-color: rgba(30,41,59,0.5); }
    .bg-slate-700 { background-color: #334155; }
    .bg-cyan-600 { background-color: #0891b2; }
    .bg-cyan-500\\/10 { background-color: rgba(6,182,212,0.1); }
    .bg-rose-600 { background-color: #e11d48; }
    .bg-rose-500\\/10 { background-color: rgba(244,63,94,0.1); }
    .bg-emerald-500\\/10 { background-color: rgba(16,185,129,0.1); }
    .bg-purple-500\\/10 { background-color: rgba(168,85,247,0.1); }
    .bg-blue-500\\/10 { background-color: rgba(59,130,246,0.1); }
    .text-white { color: #ffffff; }
    .text-slate-200 { color: #e2e8f0; }
    .text-slate-300 { color: #cbd5e1; }
    .text-slate-400 { color: #94a3b8; }
    .text-slate-500 { color: #64748b; }
    .text-cyan-400 { color: #22d3ee; }
    .text-emerald-400 { color: #34d399; }
    .text-rose-400 { color: #fb7185; }
    .text-blue-400 { color: #60a5fa; }
    .text-purple-400 { color: #c084fc; }
    .text-amber-400 { color: #fbbf24; }
    .text-xs { font-size: 0.75rem; line-height: 1rem; }
    .text-sm { font-size: 0.875rem; line-height: 1.25rem; }
    .text-lg { font-size: 1.125rem; line-height: 1.75rem; }
    .text-xl { font-size: 1.25rem; line-height: 1.75rem; }
    .text-2xl { font-size: 1.5rem; line-height: 2rem; }
    .text-3xl { font-size: 1.875rem; line-height: 2.25rem; }
    .font-semibold { font-weight: 600; }
    .font-bold { font-weight: 700; }
    .font-mono { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }
    .antialiased { -webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale; }
    .tracking-tight { letter-spacing: -0.025em; }
    .cursor-pointer { cursor: pointer; }
    .shadow-sm { box-shadow: 0 1px 2px 0 rgba(0,0,0,0.05); }
    .overflow-x-auto { overflow-x: auto; }
    .transition { transition: all 150ms cubic-bezier(0.4,0,0.2,1); }
    .leading-relaxed { line-height: 1.625; }
    .text-center { text-align: center; }
    .text-right { text-align: right; }
    .text-left { text-align: left; }
    .uppercase { text-transform: uppercase; }
    .tracking-wider { letter-spacing: 0.05em; }
    table { width: 100%; border-collapse: collapse; }
    .sm\\:flex-row { flex-direction: column; }
    @media (min-width: 640px) {
      .sm\\:flex-row { flex-direction: row; }
    }
    #map {
      height: 600px;
      width: 100%;
      border-radius: 0.75rem;
      background-color: #111827;
      background-image:
        radial-gradient(#1f2937 1px, transparent 1px),
        radial-gradient(#1f2937 1px, #111827 1px);
      background-size: 20px 20px;
      background-position: 0 0, 10px 10px;
    }
    .custom-scrollbar::-webkit-scrollbar { width: 6px; height: 6px; }
    .custom-scrollbar::-webkit-scrollbar-thumb { background: #334155; border-radius: 3px; }
    .leaflet-popup-content-wrapper {
      background-color: #1e293b !important;
      color: #f1f5f9 !important;
      border: 1px solid #475569 !important;
      border-radius: 0.5rem !important;
      box-shadow: 0 10px 25px -5px rgba(0,0,0,0.5) !important;
    }
    .leaflet-popup-tip { background-color: #1e293b !important; }
    .leaflet-control-layers-toggle {
      background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='26' height='26' viewBox='0 0 24 24' fill='none' stroke='%2338bdf8' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><polygon points='12 2 2 7 12 12 22 7 12 2'/><polyline points='2 17 12 22 22 17'/><polyline points='2 12 12 17 22 12'/></svg>") !important;
      background-size: 20px 20px !important;
      background-position: center !important;
      background-repeat: no-repeat !important;
      background-color: #1e293b !important;
      border-radius: 8px !important;
      border: 1px solid #334155 !important;
    }
    .leaflet-control-layers-expanded {
      background-color: #1e293b !important;
      color: #f8fafc !important;
      border: 1px solid #475569 !important;
      border-radius: 8px !important;
    }
    .mermaid svg { max-width: 100% !important; height: auto; }
'''

html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>GeoAI Crop Health Pipeline - Presentation Dashboard</title>
  
  <!-- Tailwind CSS removed: using self-contained embedded CSS below -->
  <!-- Favicon -->
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🌾</text></svg>">
  
  <!-- Leaflet: Local first (works offline & in file:///), Cloudflare CDN fallback without SRI integrity attribute -->
  <link rel="stylesheet" href="static/leaflet.min.css" onerror="this.onerror=null;this.href='https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css';" />
  <script src="static/leaflet.js"></script>
  <script>
    if (typeof L === 'undefined') {{
      document.write('<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">');
      document.write('<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.js"><\\/script>');
    }}
  </script>
  
  <!-- Mermaid.js for Visual Logic Diagrams -->
  <script src="https://cdnjs.cloudflare.com/ajax/libs/mermaid/10.9.0/mermaid.min.js"></script>
  <script>
    mermaid.initialize({{
      startOnLoad: false,
      theme: 'dark',
      themeVariables: {{
        darkMode: true,
        background: '#0f172a',
        primaryColor: '#0284c7',
        primaryTextColor: '#f8fafc',
        primaryBorderColor: '#38bdf8',
        lineColor: '#94a3b8',
        secondaryColor: '#7c3aed',
        tertiaryColor: '#1e293b'
      }}
    }});
  </script>
  
  <style>
{INLINE_CSS}
  </style>
</head>
<body class="min-h-screen bg-[#0b0f17] text-slate-200 antialiased p-4 md:p-6 custom-scrollbar">

  <!-- Top Presentation Header -->
  <header class="max-w-7xl mx-auto mb-6">
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-5">
      <div>
        <div class="flex items-center gap-2 mb-1">
          <span class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
            ICAETI Conference Research
          </span>
          <span class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
            Sentinel-2 MSI Level-2A
          </span>
          <span class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/20">
            PostGIS + FastAPI
          </span>
        </div>
        <h1 class="text-2xl md:text-3xl font-bold tracking-tight text-white flex items-center gap-3">
          🌾 Cloud-Native GeoAI Crop Health Monitoring
        </h1>
        <p class="text-sm text-slate-400 mt-1">
          Automated Sentinel-2 STAC Ingestion, NDVI Cloud Masking, Unsupervised Isolation Forest Anomaly Detection, & PostGIS Spatial Serving
        </p>
      </div>

      <!-- Quick Actions -->
      <div class="flex items-center gap-3">
        <button onclick="zoomToAOI()" class="px-3.5 py-2 rounded-lg bg-cyan-600 hover:bg-cyan-500 text-white text-xs font-medium transition shadow-sm flex items-center gap-2">
          🎯 Focus AOI
        </button>
        <button onclick="toggleAnomalies()" id="btn-toggle-anom" class="px-3.5 py-2 rounded-lg bg-rose-600 hover:bg-rose-500 text-white text-xs font-medium transition shadow-sm flex items-center gap-2">
          🚨 Toggle Anomalies
        </button>
        <button onclick="window.print()" class="px-3 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-medium border border-slate-700 transition">
          🖨️ Export
        </button>
      </div>
    </div>

    <!-- 4 High-Impact KPI Presentation Cards -->
    <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mt-5">
      <div class="bg-slate-900/80 border border-slate-800 rounded-xl p-4 shadow-sm hover:border-slate-700 transition">
        <div class="text-xs uppercase tracking-wider text-slate-400 font-medium">Study Region (AOI)</div>
        <div class="text-xl font-bold text-cyan-400 mt-1">Tanah Laut, ID</div>
        <div class="text-xs text-slate-500 mt-1">BBOX: 114.65°E, -3.95°S to 114.85°E, -3.75°S</div>
      </div>

      <div class="bg-slate-900/80 border border-slate-800 rounded-xl p-4 shadow-sm hover:border-slate-700 transition">
        <div class="text-xs uppercase tracking-wider text-slate-400 font-medium">Extracted Anomalies</div>
        <div class="text-xl font-bold text-rose-400 mt-1">40,361 Polygons</div>
        <div class="text-xs text-slate-500 mt-1">15.68 MB GeoJSON (16,445,025 bytes)</div>
      </div>

      <div class="bg-slate-900/80 border border-slate-800 rounded-xl p-4 shadow-sm hover:border-slate-700 transition">
        <div class="text-xs uppercase tracking-wider text-slate-400 font-medium">Pipeline Benchmark</div>
        <div class="text-xl font-bold text-emerald-400 mt-1">242.74 Seconds</div>
        <div class="text-xs text-slate-500 mt-1">120.56M Pixels (10m grid, 10,980² px)</div>
      </div>

      <div class="bg-slate-900/80 border border-slate-800 rounded-xl p-4 shadow-sm hover:border-slate-700 transition">
        <div class="text-xs uppercase tracking-wider text-slate-400 font-medium">ML Model & Param</div>
        <div class="text-xl font-bold text-purple-400 mt-1">Isolation Forest</div>
        <div class="text-xs text-slate-500 mt-1">Contamination = 0.05 | SCL 4,5 Mask</div>
      </div>
    </div>
  </header>

  <!-- Main Presentation Layout (Map + Tabs) -->
  <main class="max-w-7xl mx-auto space-y-6">
    
    <!-- Geospatial Interactive Map Section -->
    <div class="bg-slate-900/80 border border-slate-800 rounded-2xl p-4 shadow-lg relative">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between pb-3 gap-2">
        <div class="flex items-center gap-2">
          <span class="w-3 h-3 rounded-full bg-rose-500 animate-ping"></span>
          <h2 class="font-semibold text-white text-base">
            Spatial Anomaly Classification Map
          </h2>
          <span class="text-xs px-2 py-0.5 rounded bg-slate-800 text-slate-400 border border-slate-700">
            Interactive Leaflet Viewer
          </span>
        </div>

        <div class="flex items-center gap-3 text-xs">
          <!-- Layer Switcher Indicator -->
          <div class="flex items-center gap-1.5 bg-slate-800/80 px-2.5 py-1.5 rounded-lg border border-slate-700">
            <span class="w-2.5 h-2.5 rounded-full bg-cyan-400"></span>
            <span class="text-slate-300">AOI BBOX</span>
            <span class="w-2.5 h-2.5 rounded-full bg-rose-500 ml-2"></span>
            <span class="text-slate-300">Anomalous Crop Zone</span>
          </div>

          <!-- Live API vs Embedded Toggle -->
          <select id="sourceSelector" onchange="changeDataSource(this.value)" class="bg-slate-800 text-slate-200 border border-slate-700 rounded-lg px-2.5 py-1.5 focus:outline-none focus:border-cyan-500">
            <option value="embedded">Dataset: Embedded Sample (1,200 Polygons)</option>
            <option value="live">Dataset: Live FastAPI Endpoint</option>
          </select>
        </div>
      </div>

      <!-- Map Container with fallback coordinate grid -->
      <div id="map" class="shadow-inner relative z-0"></div>

      <!-- Map Floating Stats Panel -->
      <div class="absolute bottom-6 left-6 z-[1000] bg-slate-900/90 backdrop-blur border border-slate-700/80 rounded-xl p-3 text-xs max-w-xs shadow-xl hidden sm:block">
        <div class="font-semibold text-slate-200 mb-1 flex items-center gap-1.5">
          <span>📍</span> Tanah Laut Area of Interest
        </div>
        <p class="text-slate-400 leading-relaxed">
          Bounding Box: <strong>[114.65, -3.95, 114.85, -3.75]</strong>. Crimson polygons represent low-vegetation anomaly regions (<span class="text-rose-400 font-mono">anomaly = -1</span>).
        </p>
        <div class="mt-2 pt-2 border-t border-slate-800 flex justify-between text-slate-400">
          <span>CRS: <strong>EPSG:4326</strong></span>
          <span id="activePolygonCount">Loaded: 1,200 shapes</span>
        </div>
      </div>
    </div>

    <!-- Presentation Tabs: Benchmarks, Methodology, Architecture & Mermaid Logic -->
    <div class="bg-slate-900/80 border border-slate-800 rounded-2xl p-5 shadow-lg">
      <!-- Tab Buttons -->
      <div class="flex border-b border-slate-800 gap-6 text-sm font-medium mb-6">
        <button onclick="switchTab('benchmark')" id="tab-btn-benchmark" class="pb-3 border-b-2 border-cyan-400 text-cyan-400 transition flex items-center gap-2">
          📊 Benchmark Breakdown (Table I)
        </button>
        <button onclick="switchTab('methodology')" id="tab-btn-methodology" class="pb-3 border-b-2 border-transparent text-slate-400 hover:text-slate-200 transition flex items-center gap-2">
          🔬 GeoAI Methodology & Formulas
        </button>
        <button onclick="switchTab('architecture')" id="tab-btn-architecture" class="pb-3 border-b-2 border-transparent text-slate-400 hover:text-slate-200 transition flex items-center gap-2">
          🏛️ Architecture & Mermaid Logic Diagrams
        </button>
      </div>

      <!-- Tab 1: Benchmark Breakdown -->
      <div id="tab-benchmark" class="space-y-6">
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div>
            <h3 class="text-lg font-bold text-white">Table I: Phase-by-Phase Runtime Deconstruction</h3>
            <p class="text-sm text-slate-400 mt-0.5">Empirical measurement of full local pipeline execution on 120.56M pixel scene</p>
          </div>
          <div class="text-right">
            <span class="text-xs uppercase tracking-wider text-slate-400">Total Pipeline Runtime</span>
            <div class="text-2xl font-bold text-emerald-400">242.74 s (100.0%)</div>
          </div>
        </div>

        <!-- Visual Progress Bars of Stage Timing -->
        <div class="space-y-3">
          <!-- Stage 1 -->
          <div>
            <div class="flex justify-between text-xs font-medium mb-1">
              <span class="text-slate-300">Stage 1: STAC API Data Ingestion (B04, B08, SCL)</span>
              <span class="text-cyan-400 font-mono">158.13 s (65.1%)</span>
            </div>
            <div class="w-full bg-slate-800 rounded-full h-3 overflow-hidden">
              <div class="bg-cyan-500 h-3 rounded-full" style="width: 65.1%"></div>
            </div>
          </div>

          <!-- Stage 2 -->
          <div>
            <div class="flex justify-between text-xs font-medium mb-1">
              <span class="text-slate-300">Stage 2: Preprocessing (SCL Resampling & NDVI Masking)</span>
              <span class="text-blue-400 font-mono">1.45 s (0.6%)</span>
            </div>
            <div class="w-full bg-slate-800 rounded-full h-3 overflow-hidden">
              <div class="bg-blue-500 h-3 rounded-full" style="width: 2%"></div>
            </div>
          </div>

          <!-- Stage 3 -->
          <div>
            <div class="flex justify-between text-xs font-medium mb-1">
              <span class="text-slate-300">Stage 3: GeoAI Isolation Forest Inference</span>
              <span class="text-purple-400 font-mono">75.75 s (31.2%)</span>
            </div>
            <div class="w-full bg-slate-800 rounded-full h-3 overflow-hidden">
              <div class="bg-purple-500 h-3 rounded-full" style="width: 31.2%"></div>
            </div>
          </div>

          <!-- Stage 4 -->
          <div>
            <div class="flex justify-between text-xs font-medium mb-1">
              <span class="text-slate-300">Stage 4: Raster-to-Vector Feature Extraction (40,361 polygons)</span>
              <span class="text-amber-400 font-mono">5.13 s (2.1%)</span>
            </div>
            <div class="w-full bg-slate-800 rounded-full h-3 overflow-hidden">
              <div class="bg-amber-500 h-3 rounded-full" style="width: 3.5%"></div>
            </div>
          </div>

          <!-- Stage 5 -->
          <div>
            <div class="flex justify-between text-xs font-medium mb-1">
              <span class="text-slate-300">Stage 5: Database Persistence (PostGIS Insertion)</span>
              <span class="text-emerald-400 font-mono">2.26 s (0.9%)</span>
            </div>
            <div class="w-full bg-slate-800 rounded-full h-3 overflow-hidden">
              <div class="bg-emerald-500 h-3 rounded-full" style="width: 2%"></div>
            </div>
          </div>
        </div>

        <!-- Formatted Table for Paper Copy-Paste -->
        <div class="overflow-x-auto rounded-xl border border-slate-800 mt-4">
          <table class="w-full text-left text-xs text-slate-300">
            <thead class="bg-slate-800/80 text-slate-200 font-semibold border-b border-slate-700">
              <tr>
                <th class="p-3">Pipeline Stage</th>
                <th class="p-3">Technical Operation</th>
                <th class="p-3 text-right">Runtime (s)</th>
                <th class="p-3 text-right">Relative Share (%)</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-800 font-mono">
              <tr class="hover:bg-slate-800/40">
                <td class="p-3 font-sans font-medium text-white">Stage 1: Ingestion</td>
                <td class="p-3 font-sans text-slate-400">STAC Query & Streaming B04, B08, SCL</td>
                <td class="p-3 text-right text-cyan-400">158.13 s</td>
                <td class="p-3 text-right">65.1%</td>
              </tr>
              <tr class="hover:bg-slate-800/40">
                <td class="p-3 font-sans font-medium text-white">Stage 2: Preprocessing</td>
                <td class="p-3 font-sans text-slate-400">20m SCL Resample, Masking, & NDVI</td>
                <td class="p-3 text-right text-blue-400">1.45 s</td>
                <td class="p-3 text-right">0.6%</td>
              </tr>
              <tr class="hover:bg-slate-800/40">
                <td class="p-3 font-sans font-medium text-white">Stage 3: GeoAI ML</td>
                <td class="p-3 font-sans text-slate-400">Unsupervised Isolation Forest (α = 0.05)</td>
                <td class="p-3 text-right text-purple-400">75.75 s</td>
                <td class="p-3 text-right">31.2%</td>
              </tr>
              <tr class="hover:bg-slate-800/40">
                <td class="p-3 font-sans font-medium text-white">Stage 4: Vectorization</td>
                <td class="p-3 font-sans text-slate-400">rasterio.features.shapes Polygon Extraction</td>
                <td class="p-3 text-right text-amber-400">5.13 s</td>
                <td class="p-3 text-right">2.1%</td>
              </tr>
              <tr class="hover:bg-slate-800/40">
                <td class="p-3 font-sans font-medium text-white">Stage 5: Persistence</td>
                <td class="p-3 font-sans text-slate-400">WGS84 Reprojection & PostGIS Insertion</td>
                <td class="p-3 text-right text-emerald-400">2.26 s</td>
                <td class="p-3 text-right">0.9%</td>
              </tr>
              <tr class="bg-slate-800/50 font-semibold text-white">
                <td class="p-3 font-sans">Total Pipeline</td>
                <td class="p-3 font-sans">End-to-End Automated Processing</td>
                <td class="p-3 text-right text-emerald-400">242.74 s</td>
                <td class="p-3 text-right">100.0%</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Tab 2: Methodology & Formulas -->
      <div id="tab-methodology" class="hidden space-y-6">
        <div>
          <h3 class="text-lg font-bold text-white">GeoAI Mathematical Formulations</h3>
          <p class="text-sm text-slate-400 mt-0.5">Vegetation index derivation, cloud masking filters, and anomaly isolation principles</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- NDVI Formula Card -->
          <div class="bg-slate-800/50 border border-slate-700/80 rounded-xl p-4">
            <h4 class="text-sm font-semibold text-cyan-400 mb-2">1. Normalized Difference Vegetation Index (NDVI)</h4>
            <div class="bg-slate-900 p-3 rounded-lg border border-slate-800 font-mono text-center text-sm text-emerald-400 my-2">
              NDVI = (NIR - Red) / (NIR + Red) = (B08 - B04) / (B08 + B04)
            </div>
            <p class="text-xs text-slate-400 leading-relaxed mt-2">
              Measures chlorophyll absorption in Red (10m) versus structural reflectance in NIR (10m). High NDVI indicates vigorous photosynthesizing canopy, while suppressed values indicate stress, senescence, or bare ground.
            </p>
          </div>

          <!-- SCL Cloud Masking Card -->
          <div class="bg-slate-800/50 border border-slate-700/80 rounded-xl p-4">
            <h4 class="text-sm font-semibold text-blue-400 mb-2">2. SCL Scene Classification & Cloud Masking</h4>
            <div class="bg-slate-900 p-3 rounded-lg border border-slate-800 font-mono text-center text-sm text-cyan-400 my-2">
              Valid_Mask = SCL ∈ {{ 4 (Vegetation), 5 (Bare Soil) }}
            </div>
            <p class="text-xs text-slate-400 leading-relaxed mt-2">
              The 20m Scene Classification Layer (SCL) is resampled to 10m resolution via nearest-neighbor interpolation to eliminate clouds, shadow, and water contamination without introducing synthetic intermediate categorical values.
            </p>
          </div>

          <!-- Isolation Forest Card -->
          <div class="bg-slate-800/50 border border-slate-700/80 rounded-xl p-4">
            <h4 class="text-sm font-semibold text-purple-400 mb-2">3. Isolation Forest Anomaly Detection</h4>
            <div class="bg-slate-900 p-3 rounded-lg border border-slate-800 font-mono text-center text-sm text-purple-400 my-2">
              s(x, n) = 2^(- E(h(x)) / c(n)) | Contamination α = 0.05
            </div>
            <p class="text-xs text-slate-400 leading-relaxed mt-2">
              Isolates anomalous vegetative pixels using ensemble random partitioning trees. Pixels with shortest average path lengths E(h(x)) are identified as negative anomalies (<span class="font-mono text-rose-400">-1</span>), indicating localized crop failure or structural stress.
            </p>
          </div>

          <!-- Vectorization & PostGIS Card -->
          <div class="bg-slate-800/50 border border-slate-700/80 rounded-xl p-4">
            <h4 class="text-sm font-semibold text-amber-400 mb-2">4. Raster Vectorization & Spatial Indexing</h4>
            <div class="bg-slate-900 p-3 rounded-lg border border-slate-800 font-mono text-center text-sm text-amber-400 my-2">
              shapes(anomaly_mask) ➔ GeoDataFrame ➔ PostGIS (EPSG:4326)
            </div>
            <p class="text-xs text-slate-400 leading-relaxed mt-2">
              Contiguous anomalous pixels are grouped into topological polygons via GDAL/Rasterio shapes extraction, converted from native UTM Zone 50S to global WGS84 coordinates, and committed to PostGIS spatial table <span class="font-mono text-white">crop_anomalies</span>.
            </p>
          </div>
        </div>
      </div>

      <!-- Tab 3: Cloud-Native Architecture & Interactive Mermaid Diagrams -->
      <div id="tab-architecture" class="hidden space-y-6">
        <div>
          <h3 class="text-lg font-bold text-white">Cloud-Native Architecture & Core Logic Diagrams</h3>
          <p class="text-sm text-slate-400 mt-0.5">Interactive visual workflows for data ingestion, resolution harmonization, ML inference, and spatial serving</p>
        </div>

        <div class="grid grid-cols-1 gap-6">
          <!-- Logic 1: SCL Resampling & Cloud-Masked NDVI -->
          <div class="bg-slate-950 p-5 rounded-2xl border border-slate-800">
            <div class="flex items-center gap-2 mb-3">
              <span class="px-2 py-0.5 rounded bg-blue-500/10 text-blue-400 font-semibold text-xs border border-blue-500/20">Logic 1</span>
              <h4 class="text-sm font-semibold text-white">Multi-Resolution Harmonization & Cloud Masking</h4>
            </div>
            <div class="mermaid">
flowchart TD
    B04[B04 Red Band 10m]
    B08[B08 NIR Band 10m]
    SCL[SCL Scene Classification Layer 20m]

    SCL -->|Nearest Neighbor Resample| SCL10m[SCL Upsampled to 10m Grid]
    SCL10m --> MaskCheck{{Check SCL Class: Vegetation or Bare Soil}}
    MaskCheck -->|Class 4 or 5| ValidMask[valid_mask = True]
    MaskCheck -->|Cloud Shadow Water| InvalidMask[valid_mask = False: Masked Out]

    B04 --> NDVICalc[Calculate NDVI: NIR - Red / NIR + Red]
    B08 --> NDVICalc

    NDVICalc --> Apply{{Apply Validity Mask}}
    ValidMask --> Apply
    InvalidMask --> Apply
    Apply -->|Valid Pixel| Keep[Retain Float32 NDVI Value]
    Apply -->|Cloud or Invalid| SetNaN[Assign Pixel to NaN]
    Keep --> CleanRaster[Clean NDVI Matrix 10980x10980]
    SetNaN --> CleanRaster
            </div>
          </div>

          <!-- Logic 2: Isolation Forest ML Inference & Vectorization -->
          <div class="bg-slate-950 p-5 rounded-2xl border border-slate-800">
            <div class="flex items-center gap-2 mb-3">
              <span class="px-2 py-0.5 rounded bg-purple-500/10 text-purple-400 font-semibold text-xs border border-purple-500/20">Logic 2</span>
              <h4 class="text-sm font-semibold text-white">Isolation Forest Anomaly Detection & Polygon Extraction</h4>
            </div>
            <div class="mermaid">
flowchart TD
    CleanRaster[Clean NDVI Matrix] --> Flatten[Flatten Non-NaN Vegetated Pixels into 1D Array]
    Flatten --> iForest[Isolation Forest Model: Contamination 0.05]
    iForest --> Predict[Fit and Predict: +1 Normal vs -1 Anomaly]
    Predict --> Rebuild[Reconstruct 2D Spatial Raster 10980x10980]
    Rebuild --> FilterAnom[Filter Anomalous Pixels: Anomaly Score -1]
    FilterAnom --> Shapes[Extract Shapes via rasterio.features.shapes]
    Shapes --> Polygons[GeoDataFrame Polygon Topologies]
    Polygons --> Reproject[Reproject to WGS84 EPSG 4326]
    Reproject --> PostGIS[(PostGIS Table: crop_anomalies)]
            </div>
          </div>

          <!-- Logic 3: FastAPI & PostGIS Serving Sequence -->
          <div class="bg-slate-950 p-5 rounded-2xl border border-slate-800">
            <div class="flex items-center gap-2 mb-3">
              <span class="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 font-semibold text-xs border border-emerald-500/20">Logic 3</span>
              <h4 class="text-sm font-semibold text-white">FastAPI & PostGIS Single-Pass GeoJSON Serving Sequence</h4>
            </div>
            <div class="mermaid">
sequenceDiagram
    autonumber
    actor Client as Web GIS Client / Browser
    participant API as FastAPI (uvicorn :8000)
    participant PostGIS as PostgreSQL 16 + PostGIS 3.4

    Client->>API: GET /api/v1/anomalies
    API->>PostGIS: Single-pass ST_AsGeoJSON + jsonb_agg query
    Note over PostGIS: ST_AsGeoJSON(geometry)::jsonb<br/>Aggregates 40,361 polygons into FeatureCollection
    PostGIS-->>API: Stream 15.68 MB JSONB payload
    API-->>Client: 200 OK (application/json, GeoJSON)
    Note over Client: Renders interactive map layer
            </div>
          </div>
        </div>
      </div>
    </div>
  </main>

  <!-- Presentation Footer -->
  <footer class="max-w-7xl mx-auto mt-8 border-t border-slate-800/80 pt-4 pb-8 flex flex-col sm:flex-row items-center justify-between text-xs text-slate-500 gap-2">
    <div>
      Cloud-Native GeoAI Pipeline for Crop Health Monitoring • Tanah Laut Case Study
    </div>
    <div class="flex items-center gap-4">
      <span>Docker PostGIS 16</span>
      <span>•</span>
      <span>FastAPI + Uvicorn</span>
      <span>•</span>
      <span>Sentinel-2 L2A</span>
    </div>
  </footer>

  <!-- Leaflet Map Logic & Embedded GeoJSON Data -->
  <script>
    // 1. Embedded Representative GeoJSON Dataset (1,200 polygons)
    const EMBEDDED_SAMPLE = {sample_json_str};

    // 2. Tanah Laut Bounding Box [min_lon, min_lat, max_lon, max_lat]
    const BBOX = [114.65, -3.95, 114.85, -3.75]; // [min_lon, min_lat, max_lon, max_lat]
    const aoiBounds = [
      [BBOX[1], BBOX[0]], // [south, west]
      [BBOX[3], BBOX[2]]  // [north, east]
    ];

    // 3. Initialize Leaflet Map centered on Tanah Laut
    const map = L.map('map', {{
      center: [-3.85, 114.75],
      zoom: 12,
      minZoom: 8,
      maxZoom: 18
    }});

    // 4. Verified Basemaps: Google Hybrid (default), Google Satellite, OSM
    // Completely replaces CartoDB & Esri which get blocked/reset by local firewalls
    const googleHybrid = L.tileLayer('https://mt1.google.com/vt/lyrs=y&x={{x}}&y={{y}}&z={{z}}', {{
      attribution: '&copy; Google Maps (Hybrid Satellite & Labels)',
      maxZoom: 20
    }});

    const googleSatellite = L.tileLayer('https://mt1.google.com/vt/lyrs=s&x={{x}}&y={{y}}&z={{z}}', {{
      attribution: '&copy; Google Maps (Satellite)',
      maxZoom: 20
    }});

    const osm = L.tileLayer('https://tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
      maxZoom: 19
    }});

    const googleTerrain = L.tileLayer('https://mt1.google.com/vt/lyrs=p&x={{x}}&y={{y}}&z={{z}}', {{
      attribution: '&copy; Google Maps (Terrain)',
      maxZoom: 20
    }});

    // Set Google Hybrid as Default (Satellite imagery with road and town labels)
    googleHybrid.addTo(map);

    const baseMaps = {{
      "🛰️ Google Hybrid (Satellite + Labels)": googleHybrid,
      "🌍 Google Pure Satellite": googleSatellite,
      "🗺️ OpenStreetMap Standard": osm,
      "⛰️ Google Terrain": googleTerrain
    }};

    // 5. Add AOI Bounding Box Layer
    const aoiPolygon = L.rectangle(aoiBounds, {{
      color: "#22d3ee",
      weight: 2.5,
      dashArray: '6, 6',
      fillColor: "#06b6d4",
      fillOpacity: 0.08
    }}).addTo(map);

    aoiPolygon.bindPopup(`
      <div class="text-xs">
        <strong class="text-cyan-400">Tanah Laut AOI Bounding Box</strong><br>
        <strong>Min Lon:</strong> 114.65°E | <strong>Max Lon:</strong> 114.85°E<br>
        <strong>Min Lat:</strong> -3.95°S | <strong>Max Lat:</strong> -3.75°S<br>
        <span class="text-slate-400">Study Area for Automated GeoAI Monitoring</span>
      </div>
    `);

    // 6. Add Anomalies Layer
    let anomaliesLayer = null;
    let currentAnomaliesData = EMBEDDED_SAMPLE;

    function renderAnomalies(geojsonData) {{
      if (anomaliesLayer) {{
        map.removeLayer(anomaliesLayer);
      }}

      anomaliesLayer = L.geoJSON(geojsonData, {{
        style: function (feature) {{
          return {{
            color: "#f43f5e",
            weight: 1.5,
            fillColor: "#e11d48",
            fillOpacity: 0.65
          }};
        }},
        onEachFeature: function (feature, layer) {{
          layer.on({{
            mouseover: function (e) {{
              const l = e.target;
              l.setStyle({{
                weight: 3,
                color: "#fde047",
                fillColor: "#fb7185",
                fillOpacity: 0.9
              }});
              if (!L.Browser.ie && !L.Browser.opera && !L.Browser.edge) {{
                l.bringToFront();
              }}
            }},
            mouseout: function (e) {{
              anomaliesLayer.resetStyle(e.target);
            }}
          }});

          const fid = feature.properties && feature.properties.id ? feature.properties.id : 'N/A';
          layer.bindPopup(`
            <div class="text-xs p-1">
              <div class="font-bold text-rose-400 flex items-center gap-1">
                <span>⚠️</span> Crop Anomaly Detected
              </div>
              <div class="mt-1 border-t border-slate-700 pt-1 text-slate-300">
                <strong>Feature ID:</strong> <span class="font-mono">${{fid}}</span><br>
                <strong>Classification:</strong> Low NDVI Anomaly (<span class="text-rose-400 font-mono">-1</span>)<br>
                <strong>Model:</strong> Isolation Forest (α = 0.05)<br>
                <strong>CRS:</strong> EPSG:4326
              </div>
            </div>
          `);
        }}
      }}).addTo(map);

      const count = geojsonData.features ? geojsonData.features.length : 0;
      document.getElementById('activePolygonCount').innerText = `Loaded: ${{count.toLocaleString()}} shapes`;
    }}

    // Initial render
    renderAnomalies(EMBEDDED_SAMPLE);

    // Layer Controls with Custom Styling
    const overlayMaps = {{
      "🎯 AOI Bounding Box": aoiPolygon,
      "🚨 Detected Anomalies": anomaliesLayer
    }};
    L.control.layers(baseMaps, overlayMaps, {{ position: 'topright' }}).addTo(map);

    // Quick Zoom Function
    function zoomToAOI() {{
      map.fitBounds(aoiBounds, {{ padding: [30, 30] }});
    }}

    // Toggle Anomalies Visibility
    let anomaliesVisible = true;
    function toggleAnomalies() {{
      const btn = document.getElementById('btn-toggle-anom');
      if (anomaliesVisible) {{
        map.removeLayer(anomaliesLayer);
        anomaliesVisible = false;
        btn.innerText = '👁️ Show Anomalies';
        btn.className = 'px-3.5 py-2 rounded-lg bg-slate-700 hover:bg-slate-600 text-white text-xs font-medium transition shadow-sm';
      }} else {{
        map.addLayer(anomaliesLayer);
        anomaliesVisible = true;
        btn.innerText = '🚨 Toggle Anomalies';
        btn.className = 'px-3.5 py-2 rounded-lg bg-rose-600 hover:bg-rose-500 text-white text-xs font-medium transition shadow-sm';
      }}
    }}

    // Switch Data Source (Embedded vs Live FastAPI)
    async function changeDataSource(val) {{
      if (val === 'embedded') {{
        renderAnomalies(EMBEDDED_SAMPLE);
      }} else if (val === 'live') {{
        try {{
          document.getElementById('activePolygonCount').innerText = "Fetching live from FastAPI...";
          const apiUrl = window.location.origin.startsWith('http') 
            ? '/api/v1/anomalies' 
            : 'http://localhost:8000/api/v1/anomalies';
          
          const res = await fetch(apiUrl);
          if (!res.ok) throw new Error("HTTP " + res.status);
          const data = await res.json();
          renderAnomalies(data);
        }} catch (err) {{
          alert("FastAPI backend at http://localhost:8000/api/v1/anomalies is unreachable or still loading.\\nFalling back to embedded sample (1,200 shapes).");
          document.getElementById('sourceSelector').value = 'embedded';
          renderAnomalies(EMBEDDED_SAMPLE);
        }}
      }}
    }}

    // Tab Switching Logic
    function switchTab(tabName) {{
      const tabs = ['benchmark', 'methodology', 'architecture'];
      tabs.forEach(t => {{
        const el = document.getElementById('tab-' + t);
        const btn = document.getElementById('tab-btn-' + t);
        if (t === tabName) {{
          el.classList.remove('hidden');
          btn.className = 'pb-3 border-b-2 border-cyan-400 text-cyan-400 font-semibold transition flex items-center gap-2';
        }} else {{
          el.classList.add('hidden');
          btn.className = 'pb-3 border-b-2 border-transparent text-slate-400 hover:text-slate-200 transition flex items-center gap-2';
        }}
      }});

      // Trigger Mermaid render if switching to architecture tab
      if (tabName === 'architecture' && window.mermaid) {{
        setTimeout(async () => {{
          try {{
            await mermaid.run({{
              nodes: document.querySelectorAll('#tab-architecture .mermaid')
            }});
          }} catch (err) {{
            console.warn("Mermaid render error:", err);
          }}
        }}, 60);
      }}
    }}

    // Initial Zoom to AOI
    zoomToAOI();
  </script>
</body>
</html>
'''

with open('/Users/rahmat/geoAI-paper1/presentation_dashboard.html', 'w') as f:
    f.write(html_content)

print("Generated hardened presentation_dashboard.html successfully!")
