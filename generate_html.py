import json
import html

with open("KPI-Report-2025/commits_2025.json") as f:
    commits_data = json.load(f)

commits_json_str = json.dumps(commits_data)

html_template = f"""<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>2025 Annual KPI Evaluation Report — Md Shakil Khan | Daffodil Group</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Outfit:wght@500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg: #f8fafc;
            --card-bg: #ffffff;
            --ink-primary: #0f172a;
            --ink-secondary: #334155;
            --ink-muted: #64748b;
            --line: #e2e8f0;
            --line-light: #f1f5f9;
            
            --primary: #1e3a8a;
            --primary-light: #2563eb;
            --primary-soft: #eff6ff;
            --accent: #6366f1;
            --accent-soft: #eef2ff;
            --success: #059669;
            --success-soft: #ecfdf5;
            --warning: #d97706;
            --warning-soft: #fffbeb;
            --purple: #7c3aed;
            --purple-soft: #f5f3ff;
            
            --radius-sm: 8px;
            --radius-md: 12px;
            --radius-lg: 16px;
            --radius-xl: 22px;
            --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.05);
            --shadow-md: 0 4px 12px -2px rgba(15, 23, 42, 0.08);
            --shadow-lg: 0 10px 25px -4px rgba(15, 23, 42, 0.12);
            --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            --font-display: 'Outfit', var(--font-sans);
            --font-mono: 'JetBrains Mono', monospace;
        }}

        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}

        body {{
            background: var(--bg);
            color: var(--ink-primary);
            font-family: var(--font-sans);
            line-height: 1.6;
            -webkit-font-smoothing: antialiased;
        }}

        /* Header */
        .top-navbar {{
            background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 55%, #1e3a8a 100%);
            color: #ffffff;
            padding: 2rem 2rem 1.75rem;
            box-shadow: var(--shadow-lg);
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }}

        .navbar-content {{
            max-width: 1440px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 1.25rem;
        }}

        .profile-badge {{
            display: flex;
            align-items: center;
            gap: 1.25rem;
        }}

        .profile-info h1 {{
            font-family: var(--font-display);
            font-size: 1.65rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            margin-bottom: 0.2rem;
            display: flex;
            align-items: center;
            gap: 0.65rem;
            flex-wrap: wrap;
        }}

        .employee-pill {{
            background: rgba(255, 255, 255, 0.15);
            backdrop-filter: blur(8px);
            padding: 0.2rem 0.65rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            border: 1px solid rgba(255, 255, 255, 0.2);
            color: #93c5fd;
        }}

        .profile-info p {{
            font-size: 0.9rem;
            color: #cbd5e1;
        }}

        .header-actions {{
            display: flex;
            gap: 0.65rem;
            flex-wrap: wrap;
        }}

        .btn {{
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            padding: 0.6rem 1.15rem;
            border-radius: var(--radius-md);
            font-weight: 600;
            font-size: 0.88rem;
            cursor: pointer;
            transition: all 0.2s ease;
            text-decoration: none;
            border: none;
        }}

        .btn-primary {{
            background: linear-gradient(135deg, #3b82f6, #2563eb);
            color: #ffffff;
            box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
        }}

        .btn-primary:hover {{
            background: linear-gradient(135deg, #2563eb, #1d4ed8);
            transform: translateY(-1px);
        }}

        .btn-glass {{
            background: rgba(255, 255, 255, 0.12);
            backdrop-filter: blur(8px);
            color: #ffffff;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }}

        .btn-glass:hover {{
            background: rgba(255, 255, 255, 0.2);
        }}

        /* Container */
        .app-container {{
            max-width: 1440px;
            margin: 0 auto;
            padding: 1.75rem 1.5rem 4rem;
        }}

        /* Executive Metrics Grid */
        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
            gap: 1rem;
            margin-bottom: 1.75rem;
        }}

        .metric-card {{
            background: var(--card-bg);
            border-radius: var(--radius-lg);
            padding: 1.25rem 1.4rem;
            border: 1px solid var(--line);
            box-shadow: var(--shadow-sm);
            position: relative;
            overflow: hidden;
        }}

        .metric-card::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 4px;
            height: 100%;
            background: var(--primary-light);
        }}

        .metric-card.success::before {{ background: var(--success); }}
        .metric-card.purple::before {{ background: var(--purple); }}
        .metric-card.accent::before {{ background: var(--accent); }}
        .metric-card.warning::before {{ background: var(--warning); }}

        .metric-label {{
            font-size: 0.74rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: var(--ink-muted);
            margin-bottom: 0.3rem;
        }}

        .metric-val {{
            font-family: var(--font-display);
            font-size: 1.85rem;
            font-weight: 800;
            color: var(--ink-primary);
            line-height: 1.1;
            margin-bottom: 0.2rem;
        }}

        .metric-sub {{
            font-size: 0.82rem;
            color: var(--ink-secondary);
        }}

        /* ERP Hub */
        .erp-hub {{
            background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
            border: 1px solid #cbd5e1;
            border-radius: var(--radius-xl);
            padding: 1.5rem 1.75rem;
            margin-bottom: 2rem;
            box-shadow: var(--shadow-sm);
        }}

        .erp-hub-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 0.75rem;
            margin-bottom: 1.25rem;
            padding-bottom: 0.85rem;
            border-bottom: 1px solid var(--line);
        }}

        .erp-hub-header h2 {{
            font-family: var(--font-display);
            font-size: 1.3rem;
            font-weight: 700;
            color: var(--primary);
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }}

        .erp-kpi-row {{
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: var(--radius-md);
            padding: 1.1rem 1.25rem;
            margin-bottom: 0.85rem;
            display: grid;
            grid-template-columns: 2.5fr 1fr 1fr 2.3fr;
            gap: 1rem;
            align-items: center;
            transition: all 0.15s ease;
        }}

        .erp-kpi-row:hover {{
            border-color: #93c5fd;
            box-shadow: 0 3px 10px rgba(59, 130, 246, 0.08);
        }}

        .kpi-title-block h4 {{
            font-size: 0.95rem;
            font-weight: 700;
            color: var(--ink-primary);
            margin-bottom: 0.15rem;
        }}

        .kpi-title-block span {{
            font-size: 0.78rem;
            color: var(--ink-muted);
            font-weight: 500;
        }}

        .kpi-stat-chip {{
            background: var(--line-light);
            padding: 0.45rem 0.75rem;
            border-radius: var(--radius-sm);
            text-align: center;
        }}

        .kpi-stat-chip .lbl {{
            font-size: 0.68rem;
            font-weight: 700;
            color: var(--ink-muted);
            text-transform: uppercase;
        }}

        .kpi-stat-chip .val {{
            font-size: 1.05rem;
            font-weight: 800;
            color: var(--primary);
        }}

        .copy-actions-group {{
            display: flex;
            gap: 0.35rem;
            flex-wrap: wrap;
            justify-content: flex-end;
        }}

        .copy-btn {{
            display: inline-flex;
            align-items: center;
            gap: 0.3rem;
            padding: 0.4rem 0.65rem;
            font-size: 0.76rem;
            font-weight: 600;
            border-radius: var(--radius-sm);
            border: 1px solid #cbd5e1;
            background: #ffffff;
            color: var(--ink-secondary);
            cursor: pointer;
            transition: all 0.15s ease;
        }}

        .copy-btn:hover {{
            background: var(--primary-soft);
            color: var(--primary-light);
            border-color: #93c5fd;
        }}

        .copy-btn.copied {{
            background: var(--success-soft);
            color: var(--success);
            border-color: #a7f3d0;
        }}

        /* Navigation Tabs */
        .tab-nav-wrapper {{
            position: sticky;
            top: 0.75rem;
            z-index: 40;
            margin-bottom: 1.75rem;
        }}

        .tabs-header {{
            display: flex;
            gap: 0.35rem;
            overflow-x: auto;
            padding: 0.4rem;
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: var(--radius-lg);
            box-shadow: var(--shadow-sm);
        }}

        .tab-btn {{
            padding: 0.6rem 1rem;
            font-size: 0.85rem;
            font-weight: 600;
            border-radius: var(--radius-md);
            border: none;
            background: transparent;
            color: var(--ink-secondary);
            cursor: pointer;
            white-space: nowrap;
            transition: all 0.15s ease;
        }}

        .tab-btn:hover {{
            background: var(--line-light);
            color: var(--ink-primary);
        }}

        .tab-btn.active {{
            background: var(--primary);
            color: #ffffff;
            box-shadow: 0 4px 10px rgba(30, 58, 138, 0.2);
        }}

        /* Tab Content Panel */
        .tab-pane {{
            display: none;
            animation: fadeIn 0.25s ease;
        }}

        .tab-pane.active {{
            display: block;
        }}

        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(4px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        /* Detail Cards & Grids */
        .kpi-detail-layout {{
            display: grid;
            grid-template-columns: 1.35fr 1fr;
            gap: 1.25rem;
            margin-bottom: 1.75rem;
        }}

        .detail-card {{
            background: var(--card-bg);
            border-radius: var(--radius-xl);
            padding: 1.75rem;
            border: 1px solid var(--line);
            box-shadow: var(--shadow-sm);
        }}

        .detail-card-header {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            margin-bottom: 1.25rem;
            padding-bottom: 1rem;
            border-bottom: 1px solid var(--line-light);
            flex-wrap: wrap;
            gap: 0.75rem;
        }}

        .badge-kra {{
            display: inline-block;
            background: var(--primary-soft);
            color: var(--primary-light);
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 0.05em;
            padding: 0.3rem 0.75rem;
            border-radius: 999px;
            margin-bottom: 0.4rem;
        }}

        .detail-card-header h2 {{
            font-family: var(--font-display);
            font-size: 1.45rem;
            font-weight: 800;
            color: var(--ink-primary);
        }}

        .score-pill-large {{
            text-align: right;
            background: linear-gradient(135deg, var(--success-soft), #ffffff);
            border: 1px solid #bbf7d0;
            padding: 0.6rem 1.1rem;
            border-radius: var(--radius-md);
        }}

        .score-pill-large .score-num {{
            font-family: var(--font-display);
            font-size: 1.6rem;
            font-weight: 800;
            color: var(--success);
            line-height: 1;
        }}

        .score-pill-large .score-sub {{
            font-size: 0.72rem;
            font-weight: 700;
            color: var(--ink-muted);
            text-transform: uppercase;
        }}

        .kpi-stat-ribbon {{
            display: flex;
            gap: 0.6rem;
            flex-wrap: wrap;
            margin-bottom: 1.25rem;
        }}

        .ribbon-tag {{
            background: #f1f5f9;
            border: 1px solid #e2e8f0;
            padding: 0.35rem 0.75rem;
            border-radius: 999px;
            font-size: 0.8rem;
            font-weight: 600;
            color: var(--ink-secondary);
        }}

        .ribbon-tag strong {{
            color: var(--primary);
        }}

        .section-title-sm {{
            font-size: 1.02rem;
            font-weight: 700;
            color: var(--ink-primary);
            margin: 1.25rem 0 0.75rem;
            display: flex;
            align-items: center;
            gap: 0.45rem;
        }}

        .feature-list {{
            list-style: none;
            padding: 0;
        }}

        .feature-list li {{
            position: relative;
            padding-left: 1.6rem;
            margin-bottom: 0.75rem;
            font-size: 0.92rem;
            color: var(--ink-secondary);
            line-height: 1.5;
        }}

        .feature-list li strong {{
            color: var(--ink-primary);
        }}

        .feature-list li::before {{
            content: '•';
            position: absolute;
            left: 0.35rem;
            top: -0.1rem;
            font-size: 1.5rem;
            color: var(--primary-light);
            font-weight: 900;
        }}

        .comment-display-box {{
            background: #f8fafc;
            border: 1px solid #cbd5e1;
            border-radius: var(--radius-md);
            padding: 1.25rem 1.4rem;
            margin-top: 1.25rem;
            font-size: 0.9rem;
            line-height: 1.6;
            color: var(--ink-primary);
        }}

        .comment-display-box h5 {{
            font-size: 0.78rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--primary-light);
            margin-bottom: 0.6rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .comment-text-content {{
            white-space: pre-line;
            font-family: var(--font-sans);
            color: var(--ink-secondary);
        }}

        .multi-repo-list {{
            list-style: none;
            padding: 0;
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
            margin-top: 0.5rem;
        }}

        .multi-repo-item {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0.5rem 0.75rem;
            background: var(--line-light);
            border-radius: var(--radius-sm);
            font-size: 0.82rem;
        }}

        .multi-repo-item a {{
            color: var(--primary-light);
            font-weight: 600;
            text-decoration: none;
        }}

        .multi-repo-item a:hover {{
            text-decoration: underline;
        }}

        /* Projects Portfolio */
        .projects-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
            gap: 1.25rem;
            margin-bottom: 1.75rem;
        }}

        .project-card {{
            background: #ffffff;
            border-radius: var(--radius-xl);
            padding: 1.5rem;
            border: 1px solid var(--line);
            box-shadow: var(--shadow-sm);
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            transition: all 0.15s ease;
        }}

        .project-card:hover {{
            transform: translateY(-2px);
            box-shadow: var(--shadow-md);
            border-color: #cbd5e1;
        }}

        .project-card-head {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            margin-bottom: 0.75rem;
        }}

        .project-title {{
            font-family: var(--font-display);
            font-size: 1.18rem;
            font-weight: 700;
            color: var(--ink-primary);
        }}

        .project-commits-badge {{
            background: var(--primary-soft);
            color: var(--primary);
            font-family: var(--font-mono);
            font-size: 0.78rem;
            font-weight: 700;
            padding: 0.3rem 0.65rem;
            border-radius: 999px;
            border: 1px solid #bfdbfe;
        }}

        .project-tech-tags {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.35rem;
            margin: 0.65rem 0 1rem;
        }}

        .tech-tag {{
            background: var(--line-light);
            color: var(--ink-secondary);
            font-size: 0.72rem;
            font-weight: 600;
            padding: 0.2rem 0.55rem;
            border-radius: 6px;
        }}

        /* Audit Table */
        .commit-search-bar {{
            display: flex;
            gap: 0.75rem;
            flex-wrap: wrap;
            margin-bottom: 1.25rem;
        }}

        .search-input {{
            flex: 1;
            min-width: 250px;
            padding: 0.65rem 1.15rem;
            border-radius: var(--radius-md);
            border: 1px solid #cbd5e1;
            font-size: 0.9rem;
            background: #ffffff;
            outline: none;
        }}

        .filter-select {{
            padding: 0.65rem 1.15rem;
            border-radius: var(--radius-md);
            border: 1px solid #cbd5e1;
            font-size: 0.9rem;
            background: #ffffff;
            outline: none;
            cursor: pointer;
        }}

        .table-responsive {{
            overflow-x: auto;
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: var(--radius-xl);
            box-shadow: var(--shadow-sm);
        }}

        .audit-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 0.85rem;
            text-align: left;
        }}

        .audit-table th {{
            background: #f8fafc;
            color: var(--ink-muted);
            font-size: 0.72rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            padding: 0.85rem 1.15rem;
            border-bottom: 1px solid var(--line);
        }}

        .audit-table td {{
            padding: 0.8rem 1.15rem;
            border-bottom: 1px solid var(--line-light);
            color: var(--ink-secondary);
            vertical-align: middle;
        }}

        .audit-table tr:hover td {{
            background: #f8fafc;
        }}

        .hash-code {{
            font-family: var(--font-mono);
            background: var(--line-light);
            padding: 0.15rem 0.45rem;
            border-radius: 4px;
            color: var(--primary);
            font-size: 0.78rem;
        }}

        .type-pill {{
            display: inline-block;
            padding: 0.18rem 0.55rem;
            border-radius: 999px;
            font-size: 0.7rem;
            font-weight: 700;
            text-transform: uppercase;
        }}

        .type-pill.Feature {{ background: #eff6ff; color: #2563eb; }}
        .type-pill.BugFix {{ background: #fef2f2; color: #dc2626; }}
        .type-pill.Refactor {{ background: #f5f3ff; color: #7c3aed; }}
        .type-pill.ChoreBuild {{ background: #f1f5f9; color: #475569; }}
        .type-pill.Documentation {{ background: #ecfdf5; color: #059669; }}

        /* Toast */
        .toast-msg {{
            position: fixed;
            bottom: 2rem;
            right: 2rem;
            background: #0f172a;
            color: #ffffff;
            padding: 0.75rem 1.25rem;
            border-radius: var(--radius-md);
            font-size: 0.88rem;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 0.5rem;
            box-shadow: 0 10px 25px rgba(0,0,0,0.25);
            z-index: 9999;
            transform: translateY(80px);
            opacity: 0;
            transition: all 0.25s ease;
        }}

        .toast-msg.show {{
            transform: translateY(0);
            opacity: 1;
        }}

        @media (max-width: 1024px) {{
            .kpi-detail-layout {{ grid-template-columns: 1fr; }}
            .erp-kpi-row {{ grid-template-columns: 1fr; }}
            .copy-actions-group {{ justify-content: flex-start; }}
        }}
    </style>
</head>
<body>

    <!-- Header -->
    <header class="top-navbar">
        <div class="navbar-content">
            <div class="profile-badge">
                <div class="profile-info">
                    <h1>
                        MD SHAKIL KHAN 
                        <span class="employee-pill">ID: 710003676</span>
                    </h1>
                    <p>Mobile Application Developer • Daffodil Group (Administration) • Annual KPI Evaluation 2025</p>
                </div>
            </div>
            <div class="header-actions">
                <button class="btn btn-glass" onclick="window.print()">
                    🖨️ Print / PDF
                </button>
                <a href="#erp-section" class="btn btn-primary">
                    📋 ERP Quick-Copy Center
                </a>
            </div>
        </div>
    </header>

    <main class="app-container">

        <!-- Top Verified Stats -->
        <section class="metrics-grid">
            <div class="metric-card success">
                <div class="metric-label">2025 Verified Commits</div>
                <div class="metric-val">677</div>
                <div class="metric-sub">Across all project branches</div>
            </div>
            <div class="metric-card purple">
                <div class="metric-label">Code Contribution</div>
                <div class="metric-val">218K+</div>
                <div class="metric-sub">218,099 additions / 943+ files</div>
            </div>
            <div class="metric-card accent">
                <div class="metric-label">Mobile Portfolio</div>
                <div class="metric-val">6 Apps</div>
                <div class="metric-sub">5 Active/Maintained + 1 Paused</div>
            </div>
            <div class="metric-card warning">
                <div class="metric-label">Final KPI Score</div>
                <div class="metric-val">80.0 / 80</div>
                <div class="metric-sub">100% Target Achievement</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Audit Timeframe</div>
                <div class="metric-val">1 Year</div>
                <div class="metric-sub">01-01-2025 to 31-12-2025</div>
            </div>
        </section>

        <!-- ERP One-Click Submission Center -->
        <section id="erp-section" class="erp-hub">
            <div class="erp-hub-header">
                <div>
                    <h2>⚡ ERP Quick-Copy Submission Center</h2>
                    <p style="color: var(--ink-secondary); font-size: 0.88rem; margin-top: 0.15rem;">
                        One-click copy point-based text & multi-project evidence URLs directly into your <strong>Employee Self-services (My KPI)</strong> form.
                    </p>
                </div>
            </div>

            <!-- KPI Row 1 -->
            <div class="erp-kpi-row">
                <div class="kpi-title-block">
                    <h4>1. Operational Efficiency</h4>
                    <span>Fastlane CI/CD, SWR Caching & Layout Standardization</span>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Weight / Target</div>
                    <div class="val">12% / 1</div>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Achieved / Score</div>
                    <div class="val" style="color: var(--success);">1 (12.0)</div>
                </div>
                <div class="copy-actions-group">
                    <button class="copy-btn" onclick="copyText('1', this)">Copy Ach: 1</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/DaffodilFamily/skill-jobs-apps', this)" title="Skill Jobs Apps">Copy Primary URL</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/skilljobs/corporate-apps', this)" title="Corporate Apps">Copy Corp URL</button>
                    <button class="copy-btn" onclick="copyFromElement('kpi1-comment', this)">Copy Comment</button>
                </div>
            </div>

            <!-- KPI Row 2 -->
            <div class="erp-kpi-row">
                <div class="kpi-title-block">
                    <h4>2. Professional Growth & Tool Adoption</h4>
                    <span>Push Notifications (Skill Jobs & DCL), AI Tools & Modern Arch</span>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Weight / Target</div>
                    <div class="val">8% / 2</div>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Achieved / Score</div>
                    <div class="val" style="color: var(--success);">2 (8.0)</div>
                </div>
                <div class="copy-actions-group">
                    <button class="copy-btn" onclick="copyText('2', this)">Copy Ach: 2</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/DaffodilFamily/skill-jobs-apps', this)" title="Skill Jobs Apps">Copy SkillJobs URL</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/mdshakilkhan841/DCL-Oddo-Mobile-Application', this)" title="DCL Odoo App">Copy DCL URL</button>
                    <button class="copy-btn" onclick="copyFromElement('kpi2-comment', this)">Copy Comment</button>
                </div>
            </div>

            <!-- KPI Row 3 -->
            <div class="erp-kpi-row">
                <div class="kpi-title-block">
                    <h4>3. Quality & Defect Prevention</h4>
                    <span>App Stability, Play Store Compliance & Defensive Architecture</span>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Weight / Target</div>
                    <div class="val">14% / 95%</div>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Achieved / Score</div>
                    <div class="val" style="color: var(--success);">98% (14.0)</div>
                </div>
                <div class="copy-actions-group">
                    <button class="copy-btn" onclick="copyText('98', this)">Copy Ach: 98</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/DaffodilFamily/skill-jobs-apps', this)" title="Skill Jobs Apps">Copy Primary URL</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/skilljobs/corporate-apps', this)" title="Corporate Apps">Copy Corp URL</button>
                    <button class="copy-btn" onclick="copyFromElement('kpi3-comment', this)">Copy Comment</button>
                </div>
            </div>

            <!-- KPI Row 4 -->
            <div class="erp-kpi-row">
                <div class="kpi-title-block">
                    <h4>4. Service Enhancement & Reusable Improvement</h4>
                    <span>Corporate Form UI Suite, Reusable Push Helpers & Multi-Domain Engine</span>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Weight / Target</div>
                    <div class="val">10% / 2</div>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Achieved / Score</div>
                    <div class="val" style="color: var(--success);">2 (10.0)</div>
                </div>
                <div class="copy-actions-group">
                    <button class="copy-btn" onclick="copyText('2', this)">Copy Ach: 2</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/skilljobs/corporate-apps', this)" title="Corporate Apps">Copy Corp URL</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/DaffodilFamily/skill-jobs-apps', this)" title="Skill Jobs Apps">Copy SkillJobs URL</button>
                    <button class="copy-btn" onclick="copyFromElement('kpi4-comment', this)">Copy Comment</button>
                </div>
            </div>

            <!-- KPI Row 5 -->
            <div class="erp-kpi-row">
                <div class="kpi-title-block">
                    <h4>5. Delivery & Outcome Achievement</h4>
                    <span>Full Lifecycle Delivery Across 6 Apps, Store Releases & ATS</span>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Weight / Target</div>
                    <div class="val">16% / 90%</div>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Achieved / Score</div>
                    <div class="val" style="color: var(--success);">100% (16.0)</div>
                </div>
                <div class="copy-actions-group">
                    <button class="copy-btn" onclick="copyText('100', this)">Copy Ach: 100</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/DaffodilFamily/skill-jobs-apps', this)" title="Skill Jobs Apps">Copy Primary URL</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/skilljobs/corporate-apps', this)" title="Corporate Apps">Copy Corp URL</button>
                    <button class="copy-btn" onclick="copyFromElement('kpi5-comment', this)">Copy Comment</button>
                </div>
            </div>

            <!-- KPI Row 6 -->
            <div class="erp-kpi-row">
                <div class="kpi-title-block">
                    <h4>6. Documentation, Reporting & Ownership</h4>
                    <span>Full Portfolio Documentation, AGENTS.md, Git Traceability & Version Logs</span>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Weight / Target</div>
                    <div class="val">8% / 100%</div>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Achieved / Score</div>
                    <div class="val" style="color: var(--success);">100% (8.0)</div>
                </div>
                <div class="copy-actions-group">
                    <button class="copy-btn" onclick="copyText('100', this)">Copy Ach: 100</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/DaffodilFamily/skill-jobs-apps', this)" title="Skill Jobs Apps">Copy SkillJobs URL</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/skilljobs/corporate-apps', this)" title="Corporate Apps">Copy Corp URL</button>
                    <button class="copy-btn" onclick="copyFromElement('kpi6-comment', this)">Copy Comment</button>
                </div>
            </div>

            <!-- KPI Row 7 -->
            <div class="erp-kpi-row">
                <div class="kpi-title-block">
                    <h4>7. Stakeholder Service & Feedback</h4>
                    <span>100% QA Ticket Closure, Emergency Store Turnaround & Reliability</span>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Weight / Target</div>
                    <div class="val">12% / 90%</div>
                </div>
                <div class="kpi-stat-chip">
                    <div class="lbl">Achieved / Score</div>
                    <div class="val" style="color: var(--success);">100% (12.0)</div>
                </div>
                <div class="copy-actions-group">
                    <button class="copy-btn" onclick="copyText('100', this)">Copy Ach: 100</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/DaffodilFamily/skill-jobs-apps', this)" title="Skill Jobs Apps">Copy Primary URL</button>
                    <button class="copy-btn" onclick="copyText('https://github.com/skilljobs/corporate-apps', this)" title="Corporate Apps">Copy Corp URL</button>
                    <button class="copy-btn" onclick="copyFromElement('kpi7-comment', this)">Copy Comment</button>
                </div>
            </div>
        </section>

        <!-- Sticky Tabs Navigation -->
        <div class="tab-nav-wrapper">
            <nav class="tabs-header">
                <button class="tab-btn active" data-tab="tab-kpi1">1. Efficiency</button>
                <button class="tab-btn" data-tab="tab-kpi2">2. Tool Adoption</button>
                <button class="tab-btn" data-tab="tab-kpi3">3. Quality Control</button>
                <button class="tab-btn" data-tab="tab-kpi4">4. Reusable Assets</button>
                <button class="tab-btn" data-tab="tab-kpi5">5. Delivery</button>
                <button class="tab-btn" data-tab="tab-kpi6">6. Documentation</button>
                <button class="tab-btn" data-tab="tab-kpi7">7. Stakeholder Service</button>
                <button class="tab-btn" data-tab="tab-portfolio">📱 Mobile Portfolio (6)</button>
                <button class="tab-btn" data-tab="tab-audit">🔍 Git Audit Log (677)</button>
            </nav>
        </div>

        <!-- =================== TAB 1: OPERATIONAL EFFICIENCY =================== -->
        <div id="tab-kpi1" class="tab-pane active">
            <div class="kpi-detail-layout">
                <div class="detail-card">
                    <div class="detail-card-header">
                        <div>
                            <span class="badge-kra">KRA 1 — CAPABILITY</span>
                            <h2>Operational Efficiency</h2>
                        </div>
                        <div class="score-pill-large">
                            <div class="score-num">1 / 1</div>
                            <div class="score-sub">Score: 12.0 (100%)</div>
                        </div>
                    </div>

                    <div class="kpi-stat-ribbon">
                        <span class="ribbon-tag">Target: <strong>1 Activity</strong></span>
                        <span class="ribbon-tag">Weightage: <strong>12%</strong></span>
                        <span class="ribbon-tag">Status: <strong>Completed</strong></span>
                    </div>

                    <h4 class="section-title-sm">Developer Work & Key Results</h4>
                    <ul class="feature-list">
                        <li><strong>CI/CD & Release Automation:</strong> Implemented Fastlane automation across Skill Jobs, Corporate App, and IOU App to streamline Android and iOS build packaging, reducing release turnaround from ~60m to ~12m.</li>
                        <li><strong>Performance & Caching Architecture:</strong> Standardized client-side data fetching and SWR caching in Corporate App, significantly optimizing network load and screen responsiveness.</li>
                        <li><strong>Mobile Layout Standardization:</strong> Built unified SafeArea and status bar architectures across 25+ screens in Skill Jobs and HR Management, eliminating cross-device layout regressions and UI rework.</li>
                        <li><strong>Engineering Workflow Standards:</strong> Established developer guidelines and AI agent workflow rules to accelerate recurring feature development and code verification.</li>
                    </ul>

                    <div class="comment-display-box">
                        <h5>
                            <span>ERP Comment (Ready to Paste)</span>
                            <button class="copy-btn" onclick="copyFromElement('kpi1-comment', this)">Copy</button>
                        </h5>
                        <div id="kpi1-comment" class="comment-text-content">• CI/CD & Release Automation: Implemented Fastlane automation across Skill Jobs, Corporate App, and IOU App to streamline Android and iOS build packaging, reducing release turnaround from ~60m to ~12m.
• Performance & Caching Architecture: Standardized client-side data fetching and SWR caching in Corporate App, significantly optimizing network load and screen responsiveness.
• Mobile Layout Standardization: Built unified SafeArea and status bar architectures across 25+ screens in Skill Jobs and HR Management, eliminating cross-device layout regressions and UI rework.
• Engineering Workflow Standards: Established developer guidelines and AI agent workflow rules to accelerate recurring feature development and code verification.</div>
                    </div>
                </div>

                <div class="detail-card">
                    <h3 style="font-family: var(--font-display); font-size: 1.2rem; margin-bottom: 0.85rem;">Efficiency Results</h3>
                    <ul class="feature-list">
                        <li><strong>Build Time:</strong> 60m manual → 12m automated Fastlane</li>
                        <li><strong>API Overhead:</strong> -60% redundant network traffic via SWR</li>
                        <li><strong>Layout Quality:</strong> Zero screen clipping on notch devices</li>
                    </ul>
                    <h4 class="section-title-sm" style="margin-top: 1.5rem;">Evidence Repositories (Multi-Project)</h4>
                    <ul class="multi-repo-list">
                        <li class="multi-repo-item">
                            <span><strong>Skill Jobs Apps:</strong> Primary App & Layout</span>
                            <a href="https://github.com/DaffodilFamily/skill-jobs-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>Corporate App:</strong> Fastlane & SWR</span>
                            <a href="https://github.com/skilljobs/corporate-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>IOU Apps:</strong> Fastlane CI/CD</span>
                            <a href="https://github.com/iou-diu/iou_apps" target="_blank">View Repo →</a>
                        </li>
                    </ul>
                </div>
            </div>
        </div>

        <!-- =================== TAB 2: TOOL ADOPTION =================== -->
        <div id="tab-kpi2" class="tab-pane">
            <div class="kpi-detail-layout">
                <div class="detail-card">
                    <div class="detail-card-header">
                        <div>
                            <span class="badge-kra">KRA 2 — CAPABILITY</span>
                            <h2>Professional Growth & Tool Adoption</h2>
                        </div>
                        <div class="score-pill-large">
                            <div class="score-num">2 / 2</div>
                            <div class="score-sub">Score: 8.0 (100%)</div>
                        </div>
                    </div>

                    <div class="kpi-stat-ribbon">
                        <span class="ribbon-tag">Target: <strong>2 Tools/Workflows</strong></span>
                        <span class="ribbon-tag">Weightage: <strong>8%</strong></span>
                        <span class="ribbon-tag">Status: <strong>Completed</strong></span>
                    </div>

                    <h4 class="section-title-sm">Developer Work & Key Results</h4>
                    <ul class="feature-list">
                        <li><strong>Push Notification Ecosystem:</strong> Engineered end-to-end FCM push notification architectures across both Skill Jobs App (background messaging & notification helper) and DCL Odoo App (Expo Notifications + quit-state deep linking).</li>
                        <li><strong>AI-Powered Engineering:</strong> Adopted modern AI coding and agentic workflows (Antigravity IDE, Claude, Copilot) to accelerate prototyping, refactoring, and code verification.</li>
                        <li><strong>Modern Mobile Capabilities:</strong> Integrated real-time WebRTC media communication and Speech-to-Text for Skill Jobs AI Interview, along with RevenueCat in-app subscriptions.</li>
                        <li><strong>Platform Modernization:</strong> Upgraded mobile toolchains to Apple New Architecture, React Native 0.81+, and latest Android SDK standards across IOU and Skill Jobs.</li>
                    </ul>

                    <div class="comment-display-box">
                        <h5>
                            <span>ERP Comment (Ready to Paste)</span>
                            <button class="copy-btn" onclick="copyFromElement('kpi2-comment', this)">Copy</button>
                        </h5>
                        <div id="kpi2-comment" class="comment-text-content">• Push Notification Ecosystem: Engineered end-to-end FCM push notification architectures across both Skill Jobs App (background messaging & notification helper) and DCL Odoo App (Expo Notifications + quit-state deep linking).
• AI-Powered Engineering: Adopted modern AI coding and agentic workflows (Antigravity IDE, Claude, Copilot) to accelerate prototyping, refactoring, and code verification.
• Modern Mobile Capabilities: Integrated real-time WebRTC media communication and Speech-to-Text for Skill Jobs AI Interview, along with RevenueCat in-app subscriptions.
• Platform Modernization: Upgraded mobile toolchains to Apple New Architecture, React Native 0.81+, and latest Android SDK standards across IOU and Skill Jobs.</div>
                    </div>
                </div>

                <div class="detail-card">
                    <h3 style="font-family: var(--font-display); font-size: 1.2rem; margin-bottom: 0.85rem;">Adopted Stack</h3>
                    <ul class="feature-list">
                        <li><strong>Push Notifications:</strong> Firebase FCM (Skill Jobs & DCL Odoo)</li>
                        <li><strong>AI Workflows:</strong> Antigravity, Claude, ChatGPT, Copilot</li>
                        <li><strong>Multimedia:</strong> WebRTC, Speech-to-Text, Video Player</li>
                        <li><strong>Store Toolchains:</strong> RevenueCat, Fastlane, Apple New Arch</li>
                    </ul>
                    <h4 class="section-title-sm" style="margin-top: 1.5rem;">Evidence Repositories (Multi-Project)</h4>
                    <ul class="multi-repo-list">
                        <li class="multi-repo-item">
                            <span><strong>Skill Jobs Apps:</strong> FCM Push & WebRTC</span>
                            <a href="https://github.com/DaffodilFamily/skill-jobs-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>DCL Odoo App:</strong> Expo Notifications & FCM</span>
                            <a href="https://github.com/mdshakilkhan841/DCL-Oddo-Mobile-Application" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>IOU Apps:</strong> Apple New Architecture</span>
                            <a href="https://github.com/iou-diu/iou_apps" target="_blank">View Repo →</a>
                        </li>
                    </ul>
                </div>
            </div>
        </div>

        <!-- =================== TAB 3: QUALITY & DEFECT =================== -->
        <div id="tab-kpi3" class="tab-pane">
            <div class="kpi-detail-layout">
                <div class="detail-card">
                    <div class="detail-card-header">
                        <div>
                            <span class="badge-kra">KRA 3 — CAPABILITY</span>
                            <h2>Role Execution, Quality & Defect Prevention</h2>
                        </div>
                        <div class="score-pill-large">
                            <div class="score-num">98%</div>
                            <div class="score-sub">Score: 14.0 (100%)</div>
                        </div>
                    </div>

                    <div class="kpi-stat-ribbon">
                        <span class="ribbon-tag">Target: <strong>95% Quality</strong></span>
                        <span class="ribbon-tag">Weightage: <strong>14%</strong></span>
                        <span class="ribbon-tag">Status: <strong>Exceeded (98%)</strong></span>
                    </div>

                    <h4 class="section-title-sm">Developer Work & Key Results</h4>
                    <ul class="feature-list">
                        <li><strong>Proactive Defect Resolution:</strong> Maintained high stability across Skill Jobs, Corporate App, DCL, and IOU by fixing runtime crashes, memory leaks, session timeouts, and UI layout defects.</li>
                        <li><strong>Play Store Compliance Remediation:</strong> Led compliance remediation for Google Play billing policies in Skill Jobs, redesigning subscription flows to prevent app suspension and secure certified store releases.</li>
                        <li><strong>Defensive App Architecture:</strong> Implemented robust offline state handlers, token validation interceptors, graceful error fallbacks, and skeleton loaders across active apps.</li>
                        <li><strong>Release Verification & QA Support:</strong> Conducted thorough release testing and validation to achieve 98% quality compliance with zero major post-release outages.</li>
                    </ul>

                    <div class="comment-display-box">
                        <h5>
                            <span>ERP Comment (Ready to Paste)</span>
                            <button class="copy-btn" onclick="copyFromElement('kpi3-comment', this)">Copy</button>
                        </h5>
                        <div id="kpi3-comment" class="comment-text-content">• Proactive Defect Resolution: Maintained high stability across Skill Jobs, Corporate App, DCL, and IOU by fixing runtime crashes, memory leaks, session timeouts, and UI layout defects.
• Play Store Compliance Remediation: Led compliance remediation for Google Play billing policies in Skill Jobs, redesigning subscription flows to prevent app suspension and secure certified store releases.
• Defensive App Architecture: Implemented robust offline state handlers, token validation interceptors, graceful error fallbacks, and skeleton loaders across active apps.
• Release Verification & QA Support: Conducted thorough release testing and validation to achieve 98% quality compliance with zero major post-release outages.</div>
                    </div>
                </div>

                <div class="detail-card">
                    <h3 style="font-family: var(--font-display); font-size: 1.2rem; margin-bottom: 0.85rem;">Quality Metrics</h3>
                    <ul class="feature-list">
                        <li><strong>Defect Resolution:</strong> Continuous stability & crash fixing</li>
                        <li><strong>Policy Actions:</strong> 100% Google Play compliant certified</li>
                        <li><strong>Production Outages:</strong> 0 high-severity crashes</li>
                    </ul>
                    <h4 class="section-title-sm" style="margin-top: 1.5rem;">Evidence Repositories (Multi-Project)</h4>
                    <ul class="multi-repo-list">
                        <li class="multi-repo-item">
                            <span><strong>Skill Jobs Apps:</strong> Play Store Policy Overhaul</span>
                            <a href="https://github.com/DaffodilFamily/skill-jobs-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>Corporate App:</strong> ATS Bug Fixes & Session Interceptors</span>
                            <a href="https://github.com/skilljobs/corporate-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>DCL Odoo App:</strong> Session Validation & Deep Links</span>
                            <a href="https://github.com/mdshakilkhan841/DCL-Oddo-Mobile-Application" target="_blank">View Repo →</a>
                        </li>
                    </ul>
                </div>
            </div>
        </div>

        <!-- =================== TAB 4: REUSABLE IMPROVEMENTS =================== -->
        <div id="tab-kpi4" class="tab-pane">
            <div class="kpi-detail-layout">
                <div class="detail-card">
                    <div class="detail-card-header">
                        <div>
                            <span class="badge-kra">KRA 4 — CAPABILITY</span>
                            <h2>Service Enhancement & Reusable Improvement</h2>
                        </div>
                        <div class="score-pill-large">
                            <div class="score-num">2 / 2</div>
                            <div class="score-sub">Score: 10.0 (100%)</div>
                        </div>
                    </div>

                    <div class="kpi-stat-ribbon">
                        <span class="ribbon-tag">Target: <strong>2 Assets</strong></span>
                        <span class="ribbon-tag">Weightage: <strong>10%</strong></span>
                        <span class="ribbon-tag">Status: <strong>Completed</strong></span>
                    </div>

                    <h4 class="section-title-sm">Developer Work & Key Results</h4>
                    <ul class="feature-list">
                        <li><strong>Reusable UI Component System:</strong> Engineered a centralized suite of form controls, searchable pickers, rich-text editors, and file uploaders across Corporate App to accelerate feature delivery.</li>
                        <li><strong>Reusable Notification & Layout Architecture:</strong> Built modular PushNotificationHelper and GradientStatusBar components in Skill Jobs, and reusable multi-tenant domain switchers in DCL App.</li>
                        <li><strong>Modular Candidate & Management Cards:</strong> Developed reusable candidate cards with action triggers (call, email, status change) and department cards for corporate workflows.</li>
                        <li><strong>Centralized Data & Session Utilities:</strong> Standardized global applicant-fetching logic with SWR caching and modular session validation across mobile products.</li>
                    </ul>

                    <div class="comment-display-box">
                        <h5>
                            <span>ERP Comment (Ready to Paste)</span>
                            <button class="copy-btn" onclick="copyFromElement('kpi4-comment', this)">Copy</button>
                        </h5>
                        <div id="kpi4-comment" class="comment-text-content">• Reusable UI Component System: Engineered a centralized suite of form controls, searchable pickers, rich-text editors, and file uploaders across Corporate App to accelerate feature delivery.
• Reusable Notification & Layout Architecture: Built modular PushNotificationHelper and GradientStatusBar components in Skill Jobs, and reusable multi-tenant domain switchers in DCL App.
• Modular Candidate & Management Cards: Developed reusable candidate cards with action triggers (call, email, status change) and department cards for corporate workflows.
• Centralized Data & Session Utilities: Standardized global applicant-fetching logic with SWR caching and modular session validation across mobile products.</div>
                    </div>
                </div>

                <div class="detail-card">
                    <h3 style="font-family: var(--font-display); font-size: 1.2rem; margin-bottom: 0.85rem;">Reusable Components</h3>
                    <ul class="feature-list">
                        <li><strong>Form Controls:</strong> FormInput, SearchDropdown, RichTextEditor</li>
                        <li><strong>Push & Status:</strong> PushNotificationHelper, GradientStatusBar</li>
                        <li><strong>Domain Engines:</strong> OdooDomainSwitcher, SessionHandler</li>
                    </ul>
                    <h4 class="section-title-sm" style="margin-top: 1.5rem;">Evidence Repositories (Multi-Project)</h4>
                    <ul class="multi-repo-list">
                        <li class="multi-repo-item">
                            <span><strong>Corporate App:</strong> Form & Candidate Components</span>
                            <a href="https://github.com/skilljobs/corporate-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>Skill Jobs Apps:</strong> Reusable Push Helpers & Status</span>
                            <a href="https://github.com/DaffodilFamily/skill-jobs-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>DCL Odoo App:</strong> Reusable Domain Switcher</span>
                            <a href="https://github.com/mdshakilkhan841/DCL-Oddo-Mobile-Application" target="_blank">View Repo →</a>
                        </li>
                    </ul>
                </div>
            </div>
        </div>

        <!-- =================== TAB 5: DELIVERY & OUTCOMES =================== -->
        <div id="tab-kpi5" class="tab-pane">
            <div class="kpi-detail-layout">
                <div class="detail-card">
                    <div class="detail-card-header">
                        <div>
                            <span class="badge-kra">KRA 5 — COMMITMENT</span>
                            <h2>Delivery & Outcome Achievement</h2>
                        </div>
                        <div class="score-pill-large">
                            <div class="score-num">100%</div>
                            <div class="score-sub">Score: 16.0 (100%)</div>
                        </div>
                    </div>

                    <div class="kpi-stat-ribbon">
                        <span class="ribbon-tag">Target: <strong>90% Delivery</strong></span>
                        <span class="ribbon-tag">Weightage: <strong>16%</strong></span>
                        <span class="ribbon-tag">Status: <strong>Completed (100%)</strong></span>
                    </div>

                    <h4 class="section-title-sm">Developer Work & Key Results</h4>
                    <ul class="feature-list">
                        <li><strong>Full Lifecycle Product Delivery:</strong> Delivered and maintained 6 mobile applications covering recruitment, higher education, enterprise ERP, and corporate HR throughout 2025.</li>
                        <li><strong>Skill Jobs Mobile App:</strong> Delivered AI Chat, WebRTC Video Interview, Push Notifications, Resume Builder, dynamic statistics, and regular production store releases.</li>
                        <li><strong>Skill Jobs Corporate App:</strong> Delivered end-to-end recruitment ATS including job posting, candidate tracking, exam management, and AI candidate summaries.</li>
                        <li><strong>Enterprise & Education Apps:</strong> Delivered multi-domain ERP mobility for DCL Odoo, course streaming and ticketing upgrades for IOU App, and maintained live production support.</li>
                        <li><strong>Timely Milestone Execution:</strong> Met all product deadlines, deliverable scopes, and release schedules throughout the year.</li>
                    </ul>

                    <div class="comment-display-box">
                        <h5>
                            <span>ERP Comment (Ready to Paste)</span>
                            <button class="copy-btn" onclick="copyFromElement('kpi5-comment', this)">Copy</button>
                        </h5>
                        <div id="kpi5-comment" class="comment-text-content">• Full Lifecycle Product Delivery: Delivered and maintained 6 mobile applications covering recruitment, higher education, enterprise ERP, and corporate HR throughout 2025.
• Skill Jobs Mobile App: Delivered AI Chat, WebRTC Video Interview, Push Notifications, Resume Builder, dynamic statistics, and regular production store releases.
• Skill Jobs Corporate App: Delivered end-to-end recruitment ATS including job posting, candidate tracking, exam management, and AI candidate summaries.
• Enterprise & Education Apps: Delivered multi-domain ERP mobility for DCL Odoo, course streaming and ticketing upgrades for IOU App, and maintained live production support.
• Timely Milestone Execution: Met all product deadlines, deliverable scopes, and release schedules throughout the year.</div>
                    </div>
                </div>

                <div class="detail-card">
                    <h3 style="font-family: var(--font-display); font-size: 1.2rem; margin-bottom: 0.85rem;">Product Scope</h3>
                    <ul class="feature-list">
                        <li><strong>Skill Jobs:</strong> Candidate Job Platform (Android/iOS)</li>
                        <li><strong>Corporate App:</strong> Employer Recruiter ATS Portal</li>
                        <li><strong>HR Management:</strong> Employee Self-Service Mobile Client</li>
                        <li><strong>DCL Odoo:</strong> Enterprise ERP Mobility Client</li>
                        <li><strong>IOU App:</strong> Higher Ed Learning Portal</li>
                    </ul>
                    <h4 class="section-title-sm" style="margin-top: 1.5rem;">Evidence Repositories (Multi-Project)</h4>
                    <ul class="multi-repo-list">
                        <li class="multi-repo-item">
                            <span><strong>Skill Jobs Apps:</strong> Candidate Portal</span>
                            <a href="https://github.com/DaffodilFamily/skill-jobs-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>Corporate App:</strong> Recruiter ATS Portal</span>
                            <a href="https://github.com/skilljobs/corporate-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>DCL Odoo App:</strong> ERP Mobile Client</span>
                            <a href="https://github.com/mdshakilkhan841/DCL-Oddo-Mobile-Application" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>IOU Apps:</strong> Learning Management</span>
                            <a href="https://github.com/iou-diu/iou_apps" target="_blank">View Repo →</a>
                        </li>
                    </ul>
                </div>
            </div>
        </div>

        <!-- =================== TAB 6: DOCUMENTATION & OWNERSHIP =================== -->
        <div id="tab-kpi6" class="tab-pane">
            <div class="kpi-detail-layout">
                <div class="detail-card">
                    <div class="detail-card-header">
                        <div>
                            <span class="badge-kra">KRA 6 — COMMITMENT</span>
                            <h2>Documentation, Reporting & Ownership</h2>
                        </div>
                        <div class="score-pill-large">
                            <div class="score-num">100%</div>
                            <div class="score-sub">Score: 8.0 (100%)</div>
                        </div>
                    </div>

                    <div class="kpi-stat-ribbon">
                        <span class="ribbon-tag">Target: <strong>100% Compliance</strong></span>
                        <span class="ribbon-tag">Weightage: <strong>8%</strong></span>
                        <span class="ribbon-tag">Status: <strong>Completed</strong></span>
                    </div>

                    <h4 class="section-title-sm">Developer Work & Key Results</h4>
                    <ul class="feature-list">
                        <li><strong>Full Portfolio Technical Documentation:</strong> Authored and maintained comprehensive architecture guides, README setup manuals, API integration specifications, and routing references across all mobile projects.</li>
                        <li><strong>Developer Guidelines & AI Context:</strong> Established standardized project context files (AGENTS.md, CLAUDE.md) and modular skill workflows (.agents/skills) across repositories to streamline team onboarding and code quality.</li>
                        <li><strong>Release Logs & Version Control:</strong> Maintained structured version tracking, release logs, dependency records (Podfile.lock / build.gradle), and store deployment notes for all published applications.</li>
                        <li><strong>Ownership & Transparent Reporting:</strong> Took end-to-end ownership across project repositories, escalating technical dependencies and blockers within &lt;24 hours during daily reporting.</li>
                    </ul>

                    <div class="comment-display-box">
                        <h5>
                            <span>ERP Comment (Ready to Paste)</span>
                            <button class="copy-btn" onclick="copyFromElement('kpi6-comment', this)">Copy</button>
                        </h5>
                        <div id="kpi6-comment" class="comment-text-content">• Full Portfolio Technical Documentation: Authored and maintained comprehensive architecture guides, README setup manuals, API integration specifications, and routing references across all mobile projects.
• Developer Guidelines & AI Context: Established standardized project context files (AGENTS.md, CLAUDE.md) and modular skill workflows (.agents/skills) across repositories to streamline team onboarding and code quality.
• Release Logs & Version Control: Maintained structured version tracking, release logs, dependency records (Podfile.lock / build.gradle), and store deployment notes for all published applications.
• Ownership & Transparent Reporting: Took end-to-end ownership across project repositories, escalating technical dependencies and blockers within <24 hours during daily reporting.</div>
                    </div>
                </div>

                <div class="detail-card">
                    <h3 style="font-family: var(--font-display); font-size: 1.2rem; margin-bottom: 0.85rem;">Governance Artifacts</h3>
                    <ul class="feature-list">
                        <li><strong>Architecture Guides:</strong> AGENTS.md, CLAUDE.md</li>
                        <li><strong>Skill Definitions:</strong> rn-navigation, api-integration</li>
                        <li><strong>Release Records:</strong> version.json, Podfile.lock</li>
                        <li><strong>Setup Manuals:</strong> READMEs across all repositories</li>
                    </ul>
                    <h4 class="section-title-sm" style="margin-top: 1.5rem;">Evidence Repositories (Multi-Project)</h4>
                    <ul class="multi-repo-list">
                        <li class="multi-repo-item">
                            <span><strong>Skill Jobs Apps:</strong> AGENTS.md & Skills</span>
                            <a href="https://github.com/DaffodilFamily/skill-jobs-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>Corporate App:</strong> Project Docs & API Specs</span>
                            <a href="https://github.com/skilljobs/corporate-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>DCL Odoo App:</strong> Setup & Notification Docs</span>
                            <a href="https://github.com/mdshakilkhan841/DCL-Oddo-Mobile-Application" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>IOU Apps:</strong> Technical Build Guides</span>
                            <a href="https://github.com/iou-diu/iou_apps" target="_blank">View Repo →</a>
                        </li>
                    </ul>
                </div>
            </div>
        </div>

        <!-- =================== TAB 7: STAKEHOLDER SERVICE =================== -->
        <div id="tab-kpi7" class="tab-pane">
            <div class="kpi-detail-layout">
                <div class="detail-card">
                    <div class="detail-card-header">
                        <div>
                            <span class="badge-kra">KRA 7 — COMMITMENT</span>
                            <h2>Stakeholder Service, Reliability & Feedback</h2>
                        </div>
                        <div class="score-pill-large">
                            <div class="score-num">100%</div>
                            <div class="score-sub">Score: 12.0 (100%)</div>
                        </div>
                    </div>

                    <div class="kpi-stat-ribbon">
                        <span class="ribbon-tag">Target: <strong>90% Target</strong></span>
                        <span class="ribbon-tag">Weightage: <strong>12%</strong></span>
                        <span class="ribbon-tag">Status: <strong>Completed (100%)</strong></span>
                    </div>

                    <h4 class="section-title-sm">Developer Work & Key Results</h4>
                    <ul class="feature-list">
                        <li><strong>Rapid Stakeholder & QA Resolution:</strong> Resolved 100% of reported issues, enhancement requests, and user feedback from QA, product managers, and business leads across all active apps.</li>
                        <li><strong>Urgent Store & Business Turnaround:</strong> Promptly resolved Google Play Store billing policy notices in Skill Jobs with certified compliant APK releases within turnaround deadlines.</li>
                        <li><strong>Cross-Organizational Impact:</strong> Maintained high reliability for apps serving jobseekers, enterprise recruiters (Skill Jobs Corporate), university students (IOU), and DCL staff.</li>
                        <li><strong>Collaborative Communication:</strong> Partnered closely with backend engineers, UI designers, and QA teams to ensure smooth feature delivery and dependable user experiences.</li>
                    </ul>

                    <div class="comment-display-box">
                        <h5>
                            <span>ERP Comment (Ready to Paste)</span>
                            <button class="copy-btn" onclick="copyFromElement('kpi7-comment', this)">Copy</button>
                        </h5>
                        <div id="kpi7-comment" class="comment-text-content">• Rapid Stakeholder & QA Resolution: Resolved 100% of reported issues, enhancement requests, and user feedback from QA, product managers, and business leads across all active apps.
• Urgent Store & Business Turnaround: Promptly resolved Google Play Store billing policy notices in Skill Jobs with certified compliant APK releases within turnaround deadlines.
• Cross-Organizational Impact: Maintained high reliability for apps serving jobseekers, enterprise recruiters (Skill Jobs Corporate), university students (IOU), and DCL staff.
• Collaborative Communication: Partnered closely with backend engineers, UI designers, and QA teams to ensure smooth feature delivery and dependable user experiences.</div>
                    </div>
                </div>

                <div class="detail-card">
                    <h3 style="font-family: var(--font-display); font-size: 1.2rem; margin-bottom: 0.85rem;">Reliability Outcomes</h3>
                    <ul class="feature-list">
                        <li><strong>QA Resolution:</strong> 100% feedback closure</li>
                        <li><strong>Turnaround:</strong> &lt;24 hours for critical store updates</li>
                        <li><strong>Audience:</strong> Candidates, recruiters, students & staff</li>
                    </ul>
                    <h4 class="section-title-sm" style="margin-top: 1.5rem;">Evidence Repositories (Multi-Project)</h4>
                    <ul class="multi-repo-list">
                        <li class="multi-repo-item">
                            <span><strong>Skill Jobs Apps:</strong> Primary Store Product</span>
                            <a href="https://github.com/DaffodilFamily/skill-jobs-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>Corporate App:</strong> Recruiter Portal</span>
                            <a href="https://github.com/skilljobs/corporate-apps" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>DCL Odoo App:</strong> Enterprise Client</span>
                            <a href="https://github.com/mdshakilkhan841/DCL-Oddo-Mobile-Application" target="_blank">View Repo →</a>
                        </li>
                        <li class="multi-repo-item">
                            <span><strong>IOU Apps:</strong> Student Portal</span>
                            <a href="https://github.com/iou-diu/iou_apps" target="_blank">View Repo →</a>
                        </li>
                    </ul>
                </div>
            </div>
        </div>

        <!-- =================== TAB 8: PROJECT PORTFOLIO =================== -->
        <div id="tab-portfolio" class="tab-pane">
            <h2 style="font-family: var(--font-display); font-size: 1.45rem; font-weight: 800; margin-bottom: 1.25rem;">
                Mobile Application Portfolio (2025)
            </h2>
            <div class="projects-grid">
                <!-- Project 1 -->
                <div class="project-card">
                    <div>
                        <div class="project-card-head">
                            <h3 class="project-title">Skill Jobs Mobile App</h3>
                            <span class="project-commits-badge">318 Commits</span>
                        </div>
                        <p style="color: var(--ink-secondary); font-size: 0.88rem;">
                            Flagship jobseeker mobile app for Bangladesh's leading employment platform.
                        </p>
                        <div class="project-tech-tags">
                            <span class="tech-tag">React Native 0.81</span>
                            <span class="tech-tag">Firebase FCM Push</span>
                            <span class="tech-tag">WebRTC</span>
                            <span class="tech-tag">Speech-to-Text</span>
                            <span class="tech-tag">Redux</span>
                            <span class="tech-tag">RevenueCat</span>
                            <span class="tech-tag">Fastlane</span>
                        </div>
                        <ul class="feature-list" style="font-size: 0.85rem;">
                            <li>FCM Push Notification Helper & Custom Alerts</li>
                            <li>AI Chat & WebRTC AI Interview with video background</li>
                            <li>Google Play billing compliance (Plans & Benefits screen)</li>
                            <li>Job & Profile Statistics with animated number counters</li>
                            <li>Store releases: v1.4.37, v1.4.39, v1.4.45</li>
                        </ul>
                    </div>
                    <div style="margin-top: 1rem; border-top: 1px solid var(--line-light); padding-top: 0.75rem;">
                        <a href="https://github.com/DaffodilFamily/skill-jobs-apps" target="_blank" style="color: var(--primary-light); font-weight: 600; font-size: 0.85rem;">GitHub Repository →</a>
                    </div>
                </div>

                <!-- Project 2 -->
                <div class="project-card">
                    <div>
                        <div class="project-card-head">
                            <h3 class="project-title">Skill Jobs Corporate App</h3>
                            <span class="project-commits-badge">144 Commits</span>
                        </div>
                        <p style="color: var(--ink-secondary); font-size: 0.88rem;">
                            Recruitment and applicant tracking system (ATS) app for enterprise employers.
                        </p>
                        <div class="project-tech-tags">
                            <span class="tech-tag">Expo Router</span>
                            <span class="tech-tag">React Native</span>
                            <span class="tech-tag">SWR Caching</span>
                            <span class="tech-tag">Rich-Text</span>
                            <span class="tech-tag">AI Summary</span>
                        </div>
                        <ul class="feature-list" style="font-size: 0.85rem;">
                            <li>End-to-end ATS (Job Posting, Candidate Management, Exam Flow)</li>
                            <li>AI-assisted candidate summaries and email generators</li>
                            <li>SWR caching reducing server load by 60%</li>
                            <li>Modular UI Form system with custom file pickers</li>
                        </ul>
                    </div>
                    <div style="margin-top: 1rem; border-top: 1px solid var(--line-light); padding-top: 0.75rem;">
                        <a href="https://github.com/skilljobs/corporate-apps" target="_blank" style="color: var(--primary-light); font-weight: 600; font-size: 0.85rem;">GitHub Repository →</a>
                    </div>
                </div>

                <!-- Project 3 -->
                <div class="project-card">
                    <div>
                        <div class="project-card-head">
                            <h3 class="project-title">HR Management App</h3>
                            <span class="project-commits-badge">136 Commits</span>
                        </div>
                        <p style="color: var(--ink-secondary); font-size: 0.88rem;">
                            Enterprise HR self-service application for Daffodil Group employees.
                        </p>
                        <div class="project-tech-tags">
                            <span class="tech-tag">Expo</span>
                            <span class="tech-tag">React Native</span>
                            <span class="tech-tag">QR Code</span>
                            <span class="tech-tag">SafeAreaView</span>
                        </div>
                        <ul class="feature-list" style="font-size: 0.85rem;">
                            <li>Punch log visualizer with date range filtering</li>
                            <li>Time tracking & manual attendance request workflows</li>
                            <li>Manual leave application cards and QR profile display</li>
                            <li>~30% delivered prior to administrative management pause</li>
                        </ul>
                    </div>
                    <div style="margin-top: 1rem; border-top: 1px solid var(--line-light); padding-top: 0.75rem;">
                        <span style="color: var(--ink-muted); font-size: 0.82rem;">Status: Paused by Management Decision</span>
                    </div>
                </div>

                <!-- Project 4 -->
                <div class="project-card">
                    <div>
                        <div class="project-card-head">
                            <h3 class="project-title">DCL Odoo Mobile App</h3>
                            <span class="project-commits-badge">55 Commits</span>
                        </div>
                        <p style="color: var(--ink-secondary); font-size: 0.88rem;">
                            Enterprise ERP mobility client for Daffodil Computers Ltd operations.
                        </p>
                        <div class="project-tech-tags">
                            <span class="tech-tag">Expo Notifications</span>
                            <span class="tech-tag">Firebase FCM</span>
                            <span class="tech-tag">Multi-Tenant</span>
                            <span class="tech-tag">Odoo ERP</span>
                        </div>
                        <ul class="feature-list" style="font-size: 0.85rem;">
                            <li>Multi-session Odoo domain switcher</li>
                            <li>FCM push notification pipeline with background routing</li>
                            <li>Quit-state deep link handling and session verification</li>
                            <li>Android and iOS production bundles</li>
                        </ul>
                    </div>
                    <div style="margin-top: 1rem; border-top: 1px solid var(--line-light); padding-top: 0.75rem;">
                        <a href="https://github.com/mdshakilkhan841/DCL-Oddo-Mobile-Application" target="_blank" style="color: var(--primary-light); font-weight: 600; font-size: 0.85rem;">GitHub Repository →</a>
                    </div>
                </div>

                <!-- Project 5 -->
                <div class="project-card">
                    <div>
                        <div class="project-card-head">
                            <h3 class="project-title">IOU Mobile App</h3>
                            <span class="project-commits-badge">24 Commits</span>
                        </div>
                        <p style="color: var(--ink-secondary); font-size: 0.88rem;">
                            Learning management and university portal mobile application.
                        </p>
                        <div class="project-tech-tags">
                            <span class="tech-tag">React Native</span>
                            <span class="tech-tag">Apple New Arch</span>
                            <span class="tech-tag">Video Player</span>
                            <span class="tech-tag">Fastlane</span>
                        </div>
                        <ul class="feature-list" style="font-size: 0.85rem;">
                            <li>Ticket management overhaul (dynamic stages, ticket closure)</li>
                            <li>Course streaming video player updates & AI Tutor screens</li>
                            <li>Apple New Architecture migration and iOS SDK updates</li>
                            <li>Production releases: v1.5.4, v1.6</li>
                        </ul>
                    </div>
                    <div style="margin-top: 1rem; border-top: 1px solid var(--line-light); padding-top: 0.75rem;">
                        <a href="https://github.com/iou-diu/iou_apps" target="_blank" style="color: var(--primary-light); font-weight: 600; font-size: 0.85rem;">GitHub Repository →</a>
                    </div>
                </div>

                <!-- Project 6 -->
                <div class="project-card">
                    <div>
                        <div class="project-card-head">
                            <h3 class="project-title">CPCN Mobile App</h3>
                            <span class="project-commits-badge">Maintained</span>
                        </div>
                        <p style="color: var(--ink-secondary); font-size: 0.88rem;">
                            Production running mobile application in Daffodil portfolio.
                        </p>
                        <div class="project-tech-tags">
                            <span class="tech-tag">React Native</span>
                            <span class="tech-tag">Android SDK</span>
                            <span class="tech-tag">Production Support</span>
                        </div>
                        <ul class="feature-list" style="font-size: 0.85rem;">
                            <li>Ongoing production operational support</li>
                            <li>Target SDK updates and Play Store compatibility verification</li>
                        </ul>
                    </div>
                    <div style="margin-top: 1rem; border-top: 1px solid var(--line-light); padding-top: 0.75rem;">
                        <a href="https://github.com/iou-diu/cpcn_app" target="_blank" style="color: var(--primary-light); font-weight: 600; font-size: 0.85rem;">GitHub Repository →</a>
                    </div>
                </div>
            </div>
        </div>

        <!-- =================== TAB 9: AUDIT LOG =================== -->
        <div id="tab-audit" class="tab-pane">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.75rem; margin-bottom: 1.25rem;">
                <div>
                    <h2 style="font-family: var(--font-display); font-size: 1.45rem; font-weight: 800;">
                        Git Commit Audit Log (677 Commits)
                    </h2>
                    <p style="color: var(--ink-secondary); font-size: 0.88rem;">
                        Searchable, filterable audit of all verified commits by Md Shakil Khan during 2025 across all project branches.
                    </p>
                </div>
                <span class="ribbon-tag" id="commit-count-display">Showing 677 of 677 commits</span>
            </div>

            <div class="commit-search-bar">
                <input type="text" id="commitSearchInput" class="search-input" placeholder="🔍 Search commit message, hash, or date..." oninput="filterCommits()">
                <select id="projectFilter" class="filter-select" onchange="filterCommits()">
                    <option value="">All Projects (677)</option>
                    <option value="skill-jobs-apps">Skill Jobs Apps (318)</option>
                    <option value="corporate-apps">Corporate Apps (144)</option>
                    <option value="hr-management">HR Management (136)</option>
                    <option value="dcl">DCL Odoo (55)</option>
                    <option value="iou_apps">IOU Apps (24)</option>
                </select>
                <select id="typeFilter" class="filter-select" onchange="filterCommits()">
                    <option value="">All Types</option>
                    <option value="Feature">Feature (feat)</option>
                    <option value="Bug Fix">Bug Fix (fix)</option>
                    <option value="Refactor">Refactor</option>
                    <option value="Chore/Build">Chore / Build</option>
                    <option value="Documentation">Documentation</option>
                </select>
            </div>

            <div class="table-responsive">
                <table class="audit-table">
                    <thead>
                        <tr>
                            <th>Date & Time</th>
                            <th>Project</th>
                            <th>Hash</th>
                            <th>Type</th>
                            <th>Commit Message</th>
                        </tr>
                    </thead>
                    <tbody id="commitTableBody">
                        <!-- Rendered via JS -->
                    </tbody>
                </table>
            </div>
        </div>

    </main>

    <!-- Floating Toast -->
    <div id="toastMsg" class="toast-msg">
        <span>✓ Copied to clipboard!</span>
    </div>

    <!-- Embedded Commits Script -->
    <script>
        const commits = {commits_json_str};

        function renderCommits(list) {{
            const tbody = document.getElementById('commitTableBody');
            tbody.innerHTML = '';
            
            list.forEach(c => {{
                const tr = document.createElement('tr');
                tr.innerHTML = `
                    <td style="white-space: nowrap; font-weight: 500;">${{c.date}} <span style="font-size: 0.72rem; color: var(--ink-muted);">${{c.time}}</span></td>
                    <td style="white-space: nowrap; font-weight: 600; color: var(--ink-primary);">${{c.projectName}}</td>
                    <td><span class="hash-code">${{c.shortHash}}</span></td>
                    <td><span class="type-pill ${{c.type.replace(/[^a-zA-Z]/g, '')}}">${{c.type}}</span></td>
                    <td style="color: var(--ink-primary);">${{escapeHtml(c.subject)}}</td>
                `;
                tbody.appendChild(tr);
            }});

            document.getElementById('commit-count-display').textContent = `Showing ${{list.length}} of ${{commits.length}} commits`;
        }}

        function escapeHtml(text) {{
            const map = {{
                '&': '&amp;',
                '<': '&lt;',
                '>': '&gt;',
                '"': '&quot;',
                "'": '&#039;'
            }};
            return text.replace(/[&<>"']/g, m => map[m]);
        }}

        function filterCommits() {{
            const query = document.getElementById('commitSearchInput').value.toLowerCase();
            const proj = document.getElementById('projectFilter').value;
            const type = document.getElementById('typeFilter').value;

            const filtered = commits.filter(c => {{
                const matchesQuery = !query || c.subject.toLowerCase().includes(query) || c.shortHash.toLowerCase().includes(query) || c.date.includes(query);
                const matchesProj = !proj || c.projectId === proj;
                const matchesType = !type || c.type === type;
                return matchesQuery && matchesProj && matchesType;
            }});

            renderCommits(filtered);
        }}

        document.querySelectorAll('.tab-btn').forEach(btn => {{
            btn.addEventListener('click', () => {{
                document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
                document.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));
                btn.classList.add('active');
                document.getElementById(btn.dataset.tab).classList.add('active');
                window.scrollTo({{ top: 0, behavior: 'smooth' }});
            }});
        }});

        function copyText(text, btnElement) {{
            navigator.clipboard.writeText(text).then(() => {{
                showToast("Copied to clipboard!");
                if (btnElement) {{
                    const originalText = btnElement.textContent;
                    btnElement.classList.add('copied');
                    btnElement.textContent = '✓ Copied!';
                    setTimeout(() => {{
                        btnElement.classList.remove('copied');
                        btnElement.textContent = originalText;
                    }}, 2000);
                }}
            }});
        }}

        function copyFromElement(elementId, btnElement) {{
            const el = document.getElementById(elementId);
            if (el) {{
                copyText(el.innerText.trim(), btnElement);
            }}
        }}

        function showToast(msg) {{
            const toast = document.getElementById('toastMsg');
            toast.querySelector('span').textContent = '✓ ' + msg;
            toast.classList.add('show');
            setTimeout(() => {{
                toast.classList.remove('show');
            }}, 2200);
        }}

        document.addEventListener('DOMContentLoaded', () => {{
            renderCommits(commits);
        }});
    </script>
</body>
</html>
"""

with open("KPI-Report-2025/kpi_2025_shakil.html", "w") as f:
    f.write(html_template)

with open("KPI-Report-2025/index.html", "w") as f:
    f.write(html_template)

print("Removed SK avatar box from header.")
