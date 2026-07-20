import os

code_to_add = """    overflow: hidden;
    background-color: #f7f9f7;
}

/* Topbar */
.dashboard-topbar {
    background-color: var(--bg-white);
    height: 70px;
    min-height: 70px;
    flex-shrink: 0;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0 30px;
    border-bottom: 1px solid var(--border-color);
}
.topbar-left { display: flex; align-items: center; gap: 20px; }
.mobile-menu-toggle { display: none; background: none; border: none; font-size: 1.5rem; color: var(--text-dark); cursor: pointer; }
.mobile-logo-dash { display: none; align-items: center; gap: 8px; font-size: 1.2rem; font-weight: 700; color: var(--primary-dark); text-decoration: none; }
.mobile-logo-dash img { max-width: 140px; object-fit: contain; }
.mobile-logo-dash i { color: var(--accent-green); font-size: 1.5rem; }
.search-bar { display: flex; align-items: center; gap: 10px; background-color: var(--bg-light); padding: 8px 15px; border-radius: 8px; width: 300px; }
.search-bar i { color: var(--text-gray); }
.search-bar input { border: none; background: none; outline: none; width: 100%; font-size: 0.9rem; }

.topbar-right { display: flex; align-items: center; gap: 20px; }
.icon-btn { position: relative; background: none; border: none; font-size: 1.4rem; color: var(--text-dark); cursor: pointer; }
.notify-badge { position: absolute; top: -5px; right: -5px; background-color: #ef4444; color: white; font-size: 0.65rem; font-weight: bold; width: 16px; height: 16px; display: flex; align-items: center; justify-content: center; border-radius: 50%; border: 2px solid white; }
.icon-btn:nth-child(2) .notify-badge { background-color: var(--accent-green); }
.user-profile { display: flex; align-items: center; gap: 12px; border-left: 1px solid var(--border-color); padding-left: 20px; }
.user-profile img { width: 40px; height: 40px; border-radius: 50%; object-fit: cover; }
.user-info { display: flex; flex-direction: column; }
.user-info strong { font-size: 0.9rem; color: var(--text-dark); }
.user-info span { font-size: 0.75rem; color: var(--text-gray); }

/* Dashboard Content */
.dashboard-content {
    flex: 1;
    overflow-y: auto;
    padding: 30px;
}

/* Hero Banner */
.dash-hero-banner {
    background: linear-gradient(90deg, rgba(10,35,31,0.95) 0%, rgba(10,35,31,0.6) 100%), url('assest/img_55.webp') center/cover;
    border-radius: 12px;
    padding: 40px;
    color: white;
    margin-bottom: 25px;
}
.dash-hero-content h2 { font-size: 2rem; margin: 5px 0 10px; }
.dash-hero-content p { color: rgba(255,255,255,0.8); margin-bottom: 20px; }
.dash-hero-meta { display: flex; gap: 20px; font-size: 0.9rem; color: rgba(255,255,255,0.9); flex-wrap: wrap; }
.dash-hero-meta span { display: flex; align-items: center; gap: 8px; }

/* Stats Row */
.dash-stats-row {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
    margin-bottom: 25px;
}
.dash-stat-card {
    background: white;
    padding: 25px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    gap: 20px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.02);
    border: 1px solid var(--border-color);
}
.stat-icon { width: 60px; height: 60px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 2rem; flex-shrink: 0; }
.bg-green-light { background-color: rgba(125, 196, 60, 0.1); }
.text-green { color: var(--accent-green); }
.bg-purple-light { background-color: rgba(139, 92, 246, 0.1); }
.text-purple { color: #8b5cf6; }
.bg-yellow-light { background-color: rgba(245, 158, 11, 0.1); }
.text-yellow { color: #f59e0b; }
.bg-blue-light { background-color: rgba(59, 130, 246, 0.1); }
.text-blue { color: #3b82f6; }
.stat-data h3 { font-size: 1.8rem; margin: 0 0 2px; line-height: 1; color: var(--text-dark); }
.stat-data p { font-size: 0.9rem; color: var(--text-dark); font-weight: 600; margin: 0; }
.stat-data span { font-size: 0.75rem; color: var(--text-gray); }

/* Main Grid */
.dash-main-grid {
    display: grid;
    grid-template-columns: 1.5fr 1fr 1fr;
    gap: 25px;
}
.dash-grid-left { display: flex; flex-direction: column; gap: 25px; }
.dash-grid-middle { display: flex; flex-direction: column; gap: 25px; }
.dash-grid-right { display: flex; flex-direction: column; gap: 25px; }

/* Widgets */
.dash-widget {
    background: white;
    border-radius: 12px;
    padding: 25px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.02);
    border: 1px solid var(--border-color);
}
.widget-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; flex-wrap: wrap; gap: 10px; }
.widget-header h3 { font-size: 1.1rem; margin: 0; color: var(--text-dark); }
.widget-header a.view-all { font-size: 0.85rem; color: var(--accent-green); font-weight: 600; text-decoration: none; }
.dash-select { border: 1px solid var(--border-color); padding: 5px 10px; border-radius: 6px; color: var(--text-gray); font-size: 0.85rem; outline: none; }

/* Chart Widget */
.chart-stats-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; margin-top: 15px; }
.chart-stats-grid span { font-size: 0.8rem; color: var(--text-gray); display: block; }
.chart-stats-grid h4 { font-size: 1.2rem; margin: 5px 0; color: var(--text-dark); }
.dash-progress { height: 6px; background-color: var(--bg-light); border-radius: 3px; margin-top: 8px; overflow: hidden; }
.dash-progress-fill { height: 100%; background-color: var(--accent-green); border-radius: 3px; }

/* Schedule List */
.schedule-h-list { display: flex; gap: 15px; }
.schedule-item { display: flex; align-items: center; gap: 15px; background: var(--bg-light); padding: 15px; border-radius: 10px; flex: 1; position: relative; }
.date-box { background: white; border-radius: 8px; padding: 10px; text-align: center; font-size: 0.75rem; color: var(--text-gray); font-weight: 600; min-width: 50px; box-shadow: 0 2px 5px rgba(0,0,0,0.05); }
.date-box span { display: block; font-size: 1.2rem; color: var(--text-dark); font-weight: 700; line-height: 1; margin-top: 3px; }
.schedule-details h4 { font-size: 0.9rem; margin: 0 0 3px; color: var(--text-dark); }
.schedule-details p { font-size: 0.75rem; color: var(--text-gray); margin: 0; line-height: 1.4; }
.schedule-nav { position: absolute; right: 15px; color: var(--text-gray); cursor: pointer; }

/* Announcements */
.announcement-list { display: flex; flex-direction: column; gap: 20px; }
.announce-item { display: flex; gap: 15px; align-items: flex-start; }
.icon-box { width: 45px; height: 45px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; flex-shrink: 0; }
.announce-details h4 { font-size: 0.95rem; margin: 0 0 5px; color: var(--text-dark); }
.announce-details p { font-size: 0.85rem; color: var(--text-gray); margin: 0 0 8px; line-height: 1.4; }
.date-meta { font-size: 0.75rem; color: #999; }

/* Support Banner */
.support-banner { background: linear-gradient(135deg, var(--primary-dark) 0%, #113f38 100%); border-radius: 12px; padding: 25px; color: white; display: flex; flex-wrap: wrap; gap: 20px; justify-content: space-between; align-items: center; overflow: hidden; position: relative; }
.support-content { position: relative; z-index: 2; }
.support-content h3 { font-size: 1.2rem; margin: 0 0 5px; color: white; }
.support-content p { font-size: 0.85rem; color: rgba(255,255,255,0.8); margin: 0 0 15px; }
.dashboard-btn { background-color: white; color: var(--primary-dark); font-size: 0.85rem; padding: 8px 15px; border-radius: 6px; cursor: pointer; border: none; font-weight: 600; display: inline-flex; align-items: center; gap: 8px; }
.support-img { position: absolute; right: -20px; bottom: -20px; width: 140px; opacity: 0.9; z-index: 1; border-radius: 50%; }

/* Task List */
.task-list { display: flex; flex-direction: column; gap: 15px; }
.task-item { display: flex; flex-wrap: wrap; gap: 10px; justify-content: space-between; align-items: center; padding-bottom: 15px; border-bottom: 1px solid var(--border-color); }
.task-item:last-child { border-bottom: none; padding-bottom: 0; }
.task-info { display: flex; align-items: center; gap: 12px; }
.dot { width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; }
.bg-green { background-color: var(--accent-green); }
.bg-yellow { background-color: #f59e0b; }
.bg-purple { background-color: #8b5cf6; }
.bg-blue { background-color: #3b82f6; }
.task-info h4 { font-size: 0.9rem; margin: 0 0 3px; color: var(--text-dark); }
.badge-status { font-size: 0.7rem; padding: 4px 8px; border-radius: 50px; font-weight: 600; }
.status-progress { background-color: rgba(125, 196, 60, 0.1); color: var(--accent-green); }
.status-pending { background-color: rgba(245, 158, 11, 0.1); color: #f59e0b; }
.status-notstarted { background-color: var(--bg-light); color: var(--text-gray); }

/* Quick Links */
.quick-links-list { display: flex; flex-direction: column; gap: 15px; }
.quick-link-item { display: flex; align-items: center; gap: 15px; padding: 15px; border: 1px solid var(--border-color); border-radius: 10px; text-decoration: none; color: inherit; transition: var(--transition); }
.quick-link-item:hover { border-color: var(--accent-green); box-shadow: 0 5px 15px rgba(0,0,0,0.03); transform: translateY(-2px); }
.quick-link-item h4 { font-size: 0.95rem; margin: 0 0 3px; color: var(--text-dark); }
.quick-link-item p { font-size: 0.75rem; color: var(--text-gray); margin: 0; }
.quick-link-item > i:last-child { margin-left: auto; color: var(--text-gray); font-size: 1.2rem; }

/* Responsive Dashboard */
@media (max-width: 1400px) {
    .dash-main-grid { grid-template-columns: 1fr 1fr; }
    .dash-grid-left { grid-column: span 2; }
}

@media (max-width: 1100px) {
    .schedule-h-list { flex-direction: column; }
}

@media (max-width: 992px) {
    .dash-stats-row { grid-template-columns: 1fr 1fr; }
    .dashboard-sidebar { transform: translateX(-100%); position: fixed; height: 100vh; transition: transform 0.3s ease; }
    .dashboard-sidebar.active { transform: translateX(0); }
    .mobile-menu-toggle { display: block; }
    .mobile-logo-dash { display: flex; }
}

@media (max-width: 768px) {
    .dash-main-grid { grid-template-columns: 1fr; }
    .dash-grid-left { grid-column: span 1; }
    .dash-stats-row { grid-template-columns: 1fr; }
    .chart-stats-grid { grid-template-columns: 1fr; }
    .topbar-right .user-info { display: none; }
    .search-bar { width: 200px; }
}

@media (max-width: 576px) {
    .dashboard-content { padding: 20px 15px; }
    .dash-hero-banner { padding: 25px; }
    .dash-hero-content h2 { font-size: 1.5rem; }
    .search-bar { display: none; } /* Hide search bar on tiny screens */
    .dashboard-topbar { padding: 0 15px; }
    .dash-widget { padding: 15px !important; overflow-x: hidden; }
    .topbar-left { gap: 10px; }
}

/* Responsive Tables and Grids */
.table-responsive {
    width: 100%;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    margin-bottom: 15px;
}
.table-responsive .data-table {
    min-width: 600px; /* Forces scrolling on mobile */
}
"""

with open('style.css', 'r') as f:
    lines = f.readlines()

# The file got truncated around .dashboard-main
with open('style.css', 'w') as f:
    f.writelines(lines[:2226])
    f.write(code_to_add)
