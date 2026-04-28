# Frontend Code

## core\static\core\css\style.css
``css
/* Modern Waste Management Platform Design System */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

:root {
  /* Color Palette */
  --color-primary: #10B981; /* Emerald green */
  --color-primary-dark: #059669;
  --color-secondary: #0F172A; /* Slate dark */
  --color-background: #F8FAFC;
  --color-surface: #FFFFFF;
  --color-text-main: #1E293B;
  --color-text-muted: #64748B;
  --color-danger: #EF4444;
  --color-warning: #F59E0B;
  
  /* Radii & Shadows */
  --radius-md: 0.75rem;
  --radius-lg: 1rem;
  --radius-full: 9999px;
  --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.1);
  --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);

  /* Transitions */
  --transition-fast: 0.15s ease-in-out;
  --transition-normal: 0.3s ease-in-out;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
  font-family: 'Inter', sans-serif;
}

body {
  background-color: var(--color-background);
  color: var(--color-text-main);
  line-height: 1.6;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

/* Layout */
.container {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 1.5rem;
}

.navbar {
  background-color: var(--color-surface);
  box-shadow: var(--shadow-sm);
  padding: 1rem 0;
  position: sticky;
  top: 0;
  z-index: 1000;
}

.navbar .container {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.navbar-brand {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--color-primary);
  text-decoration: none;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.nav-links a {
  text-decoration: none;
  color: var(--color-text-muted);
  font-weight: 500;
  transition: color var(--transition-fast);
}

.nav-links a:hover {
  color: var(--color-primary);
}

/* Glassmorphism Hero/Login Area */
.glass-panel {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-lg);
  padding: 2.5rem;
}

/* Forms */
.form-group {
  margin-bottom: 1.5rem;
}

.form-label {
  display: block;
  font-weight: 500;
  margin-bottom: 0.5rem;
  color: var(--color-text-main);
}

.form-control {
  width: 100%;
  padding: 0.75rem 1rem;
  border: 1px solid #CBD5E1;
  border-radius: var(--radius-md);
  outline: none;
  font-size: 1rem;
  transition: border-color var(--transition-fast), box-shadow var(--transition-fast);
  background-color: var(--color-surface);
  color: var(--color-text-main);
}

.form-control:focus {
  border-color: var(--color-primary);
  box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.2);
}

select.form-control {
  appearance: none;
  background-image: url('data:image/svg+xml;charset=US-ASCII,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20width%3D%22292.4%22%20height%3D%22292.4%22%3E%3Cpath%20fill%3D%22%231E293B%22%20d%3D%22M287%2069.4a17.6%2017.6%200%200%200-13-5.4H18.4c-5%200-9.3%201.8-12.9%205.4A17.6%2017.6%200%200%200%200%2082.2c0%205%201.8%209.3%205.4%2012.9l128%20127.9c3.6%203.6%207.8%205.4%2012.8%205.4s9.2-1.8%2012.8-5.4L287%2095c3.5-3.5%205.4-7.8%205.4-12.8%200-5-1.9-9.2-5.5-12.8z%22%2F%3E%3C%2Fsvg%3E');
  background-repeat: no-repeat;
  background-position: right 1rem top 50%;
  background-size: 0.65rem auto;
}

/* Buttons */
.btn {
  display: inline-block;
  padding: 0.75rem 1.5rem;
  border-radius: var(--radius-md);
  font-weight: 600;
  text-align: center;
  cursor: pointer;
  transition: all var(--transition-fast);
  border: none;
  font-size: 1rem;
}

.btn-primary {
  background-color: var(--color-primary);
  color: white;
}

.btn-primary:hover {
  background-color: var(--color-primary-dark);
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
}

/* Dashboard Grid */
.dashboard-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 2rem;
  padding: 2rem 0;
}

@media (min-width: 768px) {
  .dashboard-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 1024px) {
  .dashboard-grid.three-cols {
    grid-template-columns: repeat(3, 1fr);
  }
}

/* Cards */
.card {
  background-color: var(--color-surface);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-md);
  padding: 1.5rem;
  transition: transform var(--transition-fast);
}

.card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-lg);
}

.card-header {
  font-size: 1.25rem;
  font-weight: 600;
  margin-bottom: 1rem;
  color: var(--color-secondary);
}

/* Maps */
.map-container {
  width: 100%;
  height: 350px;
  border-radius: var(--radius-md);
  overflow: hidden;
  box-shadow: var(--shadow-sm);
}

/* Badge */
.badge {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  border-radius: var(--radius-full);
  font-size: 0.875rem;
  font-weight: 600;
}

.badge-pending {
  background-color: #FEF3C7;
  color: #D97706;
}

.badge-assigned {
  background-color: #E0F2FE;
  color: #0284C7;
}

.badge-completed {
  background-color: #D1FAE5;
  color: #059669;
}

/* Login Wrapper */
.login-wrapper {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #10B981 0%, #0F172A 100%);
  padding: 2rem;
}

.login-box {
  max-width: 450px;
  width: 100%;
  text-align: center;
}

.login-logo {
  font-size: 2.5rem;
  color: var(--color-primary);
  margin-bottom: 1rem;
  display: inline-block;
  background-color: var(--color-surface);
  padding: 1rem;
  border-radius: 50%;
  box-shadow: var(--shadow-md);
}

.login-title {
  font-size: 2rem;
  font-weight: 700;
  color: var(--color-text-main);
  margin-bottom: 0.5rem;
}

.login-subtitle {
  color: var(--color-text-muted);
  margin-bottom: 2rem;
}

``

## core\templates\core\base.html
``html
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Waste Platform{% endblock %}</title>
    
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    
    <!-- Phosphor Icons -->
    <script src="https://unpkg.com/@phosphor-icons/web"></script>
    
    <!-- Custom CSS -->
    <link rel="stylesheet" href="{% static 'core/css/style.css' %}">
    
    {% block extra_head %}{% endblock %}
</head>
<body>
    {% if not hide_nav %}
    <nav class="navbar">
        <div class="container">
            <a href="{% url 'login' %}" class="navbar-brand">
                <i class="ph-fill ph-leaf"></i>
                EcoWaste
            </a>
            <div class="nav-links">
                <a href="{% url 'login' %}">Logout</a>
            </div>
        </div>
    </nav>
    {% endif %}

    <main class="container" style="flex: 1;">
        {% block content %}{% endblock %}
    </main>

    <!-- Scripts -->
    <!-- Chart.js -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    
    {% block extra_scripts %}{% endblock %}
</body>
</html>

``

## core\templates\core\login.html
``html
{% extends 'core/base.html' %}

{% block title %}Login - EcoWaste{% endblock %}

{% block content %}
<div style="display: flex; min-height: 100vh; margin: -1.5rem;"> <!-- Reset container padding -->
    <div class="login-wrapper">
        <div class="glass-panel login-box">
            <div class="login-logo">
                <i class="ph-fill ph-plant"></i>
            </div>
            <h1 class="login-title">Welcome Back</h1>
            <p class="login-subtitle">Select your role to access the portal</p>
            
            <form method="POST" action="{% url 'login' %}">
                {% csrf_token %}
                <div class="form-group" style="text-align: left;">
                    <label class="form-label" for="role">Select Role</label>
                    <select class="form-control" name="role" id="role" required>
                        <option value="" disabled selected>-- Choose your role --</option>
                        <option value="citizen">Citizen</option>
                        <option value="worker">Worker</option>
                        <option value="admin">Admin</option>
                    </select>
                </div>
                
                <button type="submit" class="btn btn-primary" style="width: 100%; margin-top: 1rem;">
                    Sign In <i class="ph-bold ph-arrow-right" style="vertical-align: middle; margin-left: 0.5rem;"></i>
                </button>
            </form>
        </div>
    </div>
</div>

<script>
    // Since we embedded login in a wrapper that spans the whole height, drop the parent container styling
    document.querySelector('main.container').style.padding = '0';
    document.querySelector('main.container').style.maxWidth = '100%';
</script>
{% endblock %}

``

## core\templates\core\citizen_dashboard.html
``html
{% extends 'core/base.html' %}

{% block title %}Citizen Dashboard - EcoWaste{% endblock %}

{% block content %}
<div style="padding-top: 2rem;">
    <h2 style="margin-bottom: 1rem;"><i class="ph-bold ph-hand-waving"></i> Hello, Citizen</h2>
    <p style="color: var(--color-text-muted); margin-bottom: 2rem;">Schedule a new waste pickup easily.</p>

    <div class="dashboard-grid">
        <!-- Request Form -->
        <div class="card">
            <h3 class="card-header"><i class="ph-bold ph-plus-circle"></i> Request Pickup</h3>
            <form action="" method="POST">
                {% csrf_token %}
                <div class="form-group">
                    <label class="form-label">Waste Type</label>
                    <select class="form-control" name="waste_type">
                        <option value="organic">Organic</option>
                        <option value="recyclable">Recyclable</option>
                        <option value="hazardous">Hazardous</option>
                        <option value="electronic">E-Waste</option>
                    </select>
                </div>
                
                <div class="form-group">
                    <label class="form-label">Pickup Date</label>
                    <input type="date" class="form-control" name="date" required>
                </div>
                
                <div class="form-group">
                    <label class="form-label">Time Slot</label>
                    <select class="form-control" name="time_slot">
                        <option value="morning">Morning (08:00 AM - 12:00 PM)</option>
                        <option value="afternoon">Afternoon (12:00 PM - 04:00 PM)</option>
                        <option value="evening">Evening (04:00 PM - 08:00 PM)</option>
                    </select>
                </div>

                <div class="form-group">
                    <label class="form-label">Pickup Location</label>
                    <input type="text" class="form-control" name="location" id="location" placeholder="Enter full address or building name" required>
                </div>

                <button type="button" class="btn btn-primary" onclick="alert('Mock Submit: Request scheduled!')">Submit Request</button>
            </form>
        </div>

        <!-- Recent Request Info -->
        <div>
            <div class="card" style="margin-bottom: 2rem;">
                <h3 class="card-header"><i class="ph-bold ph-clock-counter-clockwise"></i> Recent Request</h3>
                <div style="background: var(--color-background); padding: 1rem; border-radius: var(--radius-md);">
                    <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                        <strong>Type:</strong> <span>{{ recent_request.type }}</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                        <strong>Date:</strong> <span>{{ recent_request.date }}</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                        <strong>Time:</strong> <span>{{ recent_request.time }}</span>
                    </div>
                    <div style="display: flex; justify-content: space-between;">
                        <strong>Status:</strong> <span class="badge badge-pending">{{ recent_request.status }}</span>
                    </div>
                </div>
            </div>
            
            <div class="card" style="background: linear-gradient(135deg, #059669 0%, #10B981 100%); color: white;">
                <h3 style="margin-bottom: 1rem;"><i class="ph-fill ph-check-circle"></i> Eco Tip</h3>
                <p>Remember to rinse out your recyclable containers before binning them to avoid contamination!</p>
            </div>
        </div>
    </div>
</div>
{% endblock %}

{% block extra_scripts %}
{% endblock %}

``

## core\templates\core\worker_dashboard.html
``html
{% extends 'core/base.html' %}

{% block title %}Worker Dashboard - EcoWaste{% endblock %}

{% block content %}
<div style="padding-top: 2rem;">
    <div style="display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 2rem;">
        <div>
            <h2 style="margin-bottom: 0.5rem;"><i class="ph-bold ph-truck"></i> Daily Route</h2>
            <p style="color: var(--color-text-muted);">View your assigned pickups and navigate to them.</p>
        </div>
        <div>
            <span class="badge badge-assigned">{{ tasks|length }} Pending Assignments</span>
        </div>
    </div>

    <div style="max-width: 800px; margin: 0 auto;">
        <!-- Task List -->
        <div class="card" style="height: fit-content;">
            <h3 class="card-header">Assignments</h3>
            <div style="display: flex; flex-direction: column; gap: 1rem;">
                {% for task in tasks %}
                <div style="border: 1px solid #E2E8F0; border-radius: var(--radius-md); padding: 1rem; transition: all var(--transition-fast);">
                    <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                        <strong>{{ task.customer_name }}</strong>
                        <span class="badge badge-pending">{{ task.status }}</span>
                    </div>
                    <div style="color: var(--color-text-muted); font-size: 0.875rem; margin-bottom: 1rem;">
                        <span style="display: block; margin-bottom: 0.25rem;"><i class="ph-bold ph-recycle" style="vertical-align: middle;"></i> {{ task.type }} Default</span>
                        <span style="display: block; margin-bottom: 0.25rem;"><i class="ph-bold ph-map-pin" style="vertical-align: middle;"></i> {{ task.location }}</span>
                        <span><i class="ph-bold ph-calendar-blank" style="vertical-align: middle;"></i> {{ task.date }}</span>
                    </div>
                    <div style="display: flex; gap: 0.5rem;">
                        <button class="btn btn-primary" style="flex: 1; padding: 0.5rem;" onclick="alert('Marked as collected!')">
                            <i class="ph-bold ph-check"></i> Collect
                        </button>
                    </div>
                </div>
                {% endfor %}
            </div>
        </div>
    </div>
</div>
{% endblock %}

{% block extra_scripts %}
{% endblock %}

``

## core\templates\core\admin_dashboard.html
``html
{% extends 'core/base.html' %}

{% block title %}Admin Dashboard - Mock Reference{% endblock %}

{% block extra_head %}
<!-- Override base template styles to achieve the full-screen reference layout -->
<style>
    /* Hide the global navbar for this specific page */
    .navbar { display: none !important; }
    
    /* Reset main container limits */
    main.container {
        max-width: 100% !important;
        padding: 0 !important;
        margin: 0 !important;
    }

    body {
        margin: 0;
        background-color: #3B936E; /* The dark green from reference */
        font-family: 'Inter', sans-serif;
    }

    .admin-wrapper {
        display: flex;
        height: 100vh;
        width: 100vw;
        overflow: hidden;
    }

    /* Sidebar area */
    .sidebar {
        width: 260px;
        color: white;
        padding-top: 2rem;
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
        align-items: center;
    }

    .sidebar h2 {
        font-weight: 700;
        letter-spacing: 1px;
        margin-bottom: 2rem;
    }

    .sidebar-menu {
        width: 100%;
        list-style: none;
        padding-left: 1rem;
    }

    .sidebar-menu li {
        width: 100%;
        margin-bottom: 0.5rem;
    }

    .sidebar-menu a {
        display: flex;
        align-items: center;
        padding: 0.75rem 1rem;
        color: rgba(255, 255, 255, 0.8);
        text-decoration: none;
        font-weight: 500;
        border-radius: 30px 0 0 30px;
        transition: all 0.3s;
        gap: 15px;
    }

    .sidebar-menu a i { font-size: 1.25rem; }

    .sidebar-menu a:hover, .sidebar-menu a.active {
        background-color: white;
        color: #3B936E;
    }

    /* Support element inside sidebar at the bottom */
    .sidebar-support {
        margin-top: auto;
        margin-bottom: 2rem;
        width: 80%;
        background: rgba(255, 255, 255, 0.15);
        border-radius: 15px;
        padding: 1rem;
        text-align: center;
    }
    .sidebar-support i {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }

    /* Main Content Area */
    .main-window {
        flex: 1;
        background-color: #ffffff;
        margin: 1.5rem 1.5rem 1.5rem 0;
        border-radius: 30px;
        box-shadow: -5px 5px 20px rgba(0, 0, 0, 0.1);
        display: flex;
        flex-direction: column;
        overflow-y: auto;
    }

    .top-header {
        padding: 2rem 3rem 1rem 3rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid #f1f1f1;
    }

    .top-header h3 {
        color: #b0b0b0;
        font-weight: 400;
        font-size: 1.1rem;
    }

    .user-profile {
        display: flex;
        align-items: center;
        gap: 10px;
        color: #555;
    }
    
    .user-profile img {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        background-color: #e0e0e0;
    }

    .content-body {
        padding: 2rem 3rem;
        flex: 1;
    }

    /* 3 Stat Cards Row */
    .stats-row {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 2rem;
        margin-bottom: 2rem;
    }

    .stat-card {
        background-color: #F8F9FA;
        border-radius: 12px;
        padding: 1.5rem;
        position: relative;
    }

    .stat-card h4 {
        color: #888;
        font-weight: 500;
        font-size: 0.9rem;
        margin-bottom: 1rem;
    }

    .stat-card .value {
        font-size: 2rem;
        font-weight: 700;
        color: #333;
        margin-bottom: 0.75rem;
    }

    .stat-card .trend {
        font-size: 0.8rem;
        color: #888;
    }
    
    .stat-card .trend span {
        color: #10B981;
        font-weight: 600;
    }

    .stat-card .icon-box {
        position: absolute;
        top: 1.5rem;
        right: 1.5rem;
        width: 35px;
        height: 35px;
        border-radius: 50%;
        background-color: white;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
        color: #3B936E;
    }

    /* Layout for Bottom Section */
    .dashboard-grid-compact {
        display: grid;
        grid-template-columns: 1fr 1fr 1fr;
        gap: 1.5rem;
        margin-bottom: 2rem;
    }

    .widget-card {
        background-color: #F8F9FA;
        border-radius: 12px;
        padding: 1.5rem;
        min-height: 250px;
    }

    .widget-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1.5rem;
    }

    .widget-header h4 {
        color: #888;
        font-weight: 500;
        font-size: 0.9rem;
    }

    .btn-view-all {
        background-color: #3B936E;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 4px;
        font-size: 0.75rem;
        text-decoration: none;
    }

    /* Form Styles Minimal */
    .form-minimal input {
        width: 100%;
        padding: 0.5rem;
        margin-bottom: 0.75rem;
        border: 1px solid #e0e0e0;
        border-radius: 6px;
    }
    .form-minimal button {
        background-color: #3B936E;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 6px;
        cursor: pointer;
        width: 100%;
    }

    /* Table Minimal */
    .table-minimal {
        width: 100%;
        border-collapse: collapse;
        font-size: 0.85rem;
    }
    .table-minimal th {
        text-align: left;
        color: #888;
        padding-bottom: 0.5rem;
        border-bottom: 1px solid #ddd;
    }
    .table-minimal td {
        padding: 0.5rem 0;
        border-bottom: 1px solid #f1f1f1;
        color: #444;
    }
</style>
{% endblock %}

{% block content %}
<div class="admin-wrapper">
    <!-- Sidebar -->
    <aside class="sidebar">
        <h2>EcoWaste</h2>
        <ul class="sidebar-menu">
            <li><a href="#" id="tab-dashboard" class="active" onclick="switchTab('dashboard')"><i class="ph-bold ph-monitor"></i> Dashboard</a></li>
            <li><a href="#" id="tab-appoint" onclick="switchTab('appoint')"><i class="ph-bold ph-user-plus"></i> Appoint Worker</a></li>
            <li><a href="{% url 'login' %}"><i class="ph-bold ph-power"></i> Quit</a></li>
        </ul>
        
        <div class="sidebar-support">
            <i class="ph-bold ph-headset"></i>
            <p style="font-size: 0.85rem;">24/7 Support</p>
        </div>
    </aside>

    <!-- Main Content -->
    <main class="main-window">
        <!-- Header -->
        <header class="top-header">
            <h3>Dashboard</h3>
            <div class="user-profile">
                <img src="https://ui-avatars.com/api/?name=Admin+User&background=3B936E&color=fff" alt="User">
                <span>Admin User</span>
            </div>
        </header>

        <!-- Dynamic Body -->
        <div class="content-body">
            
            <!-- Dashboard View -->
            <div id="view-dashboard">
                <!-- Three Main Stat Cards -->
                <div class="stats-row">
                <div class="stat-card">
                    <h4>Requests</h4>
                    <div class="value">{{ total_requests }}</div>
                    <div class="trend"><span>↑ 5.67%</span> Since Last Month</div>
                    <div class="icon-box"><i class="ph-fill ph-chart-line-up"></i></div>
                </div>
                <div class="stat-card">
                    <h4>Pickups</h4>
                    <div class="value">{{ completed_pickups }}</div>
                    <div class="trend"><span style="color: #EF4444;">↓ 1.24%</span> Since Last Month</div>
                    <div class="icon-box"><i class="ph-fill ph-check-circle"></i></div>
                </div>
                <div class="stat-card">
                    <h4>Workers</h4>
                    <div class="value" id="worker-count">{{ active_workers }}</div>
                    <div class="trend"><span>↑ 12.5%</span> Since Last Month</div>
                    <div class="icon-box"><i class="ph-fill ph-users"></i></div>
                </div>
            </div>

            <!-- Charts Row (Bar, Circular, Pie) -->
            <div class="dashboard-grid-compact">
                <div class="widget-card">
                    <div class="widget-header">
                        <h4>Monthly Activity</h4>
                    </div>
                    <canvas id="barChart" height="150"></canvas>
                </div>
                <div class="widget-card" style="display: flex; flex-direction: column; align-items: center; justify-content: center;">
                    <div class="widget-header" style="width: 100%;">
                        <h4>Total Goal</h4>
                        <a href="#" class="btn-view-all">View All</a>
                    </div>
                    <!-- Circular/Doughnut single value -->
                    <div style="position: relative; width: 140px; height: 140px;">
                        <canvas id="circularChart"></canvas>
                        <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); font-weight: 700; font-size: 1.5rem; color: #333;">70%</div>
                    </div>
                </div>
                <div class="widget-card">
                    <div class="widget-header">
                        <h4>Waste Breakdown</h4>
                    </div>
                    <canvas id="pieChart" height="150"></canvas>
                </div>
                </div>
            </div> <!-- End Dashboard View -->

            <!-- Appoint Worker View -->
            <div id="view-appoint" style="display: none;">
                <!-- Custom Worker Management Row -->
                <div class="dashboard-grid-compact" style="grid-template-columns: 1fr 2fr;">
                <!-- Column 1: Add Worker Form -->
                <div class="widget-card">
                    <div class="widget-header">
                        <h4>Appoint Worker</h4>
                    </div>
                    <form id="add-worker-form" class="form-minimal">
                        <input type="text" id="w-name" placeholder="Full Name" required>
                        <input type="number" id="w-age" placeholder="Age" required min="18">
                        <input type="text" id="w-location" placeholder="Assigned Location" required>
                        <button type="submit">Add Worker</button>
                    </form>
                </div>

                <!-- Column 2: Workers List -->
                <div class="widget-card">
                    <div class="widget-header">
                        <h4>Active Workers</h4>
                        <a href="#" class="btn-view-all">View All</a>
                    </div>
                    <table class="table-minimal" id="workers-table">
                        <thead>
                            <tr>
                                <th>Name</th>
                                <th>Age</th>
                                <th>Location</th>
                                <th>Status</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for worker in workers %}
                            <tr>
                                <td>{{ worker.name }}</td>
                                <td>{{ worker.age }}</td>
                                <td>{{ worker.location }}</td>
                                <td><span style="color: #10B981;">● Active</span></td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div> <!-- End Appoint Worker View -->


        </div>
    </main>
</div>
{% endblock %}

{% block extra_scripts %}
<script>
document.addEventListener("DOMContentLoaded", function() {
    // Basic Bar Chart
    new Chart(document.getElementById('barChart').getContext('2d'), {
        type: 'bar',
        data: {
            labels: ['M', 'T', 'W', 'T', 'F', 'S', 'S'],
            datasets: [{
                label: 'Activity',
                data: [12, 19, 15, 25, 22, 30, 10],
                backgroundColor: '#3B936E',
                borderRadius: 4
            }]
        },
        options: { responsive: true, plugins: { legend: { display: false } } }
    });

    // Circular Chart (actually a Doughnut chart showing progress)
    new Chart(document.getElementById('circularChart').getContext('2d'), {
        type: 'doughnut',
        data: {
            datasets: [{
                data: [70, 30],
                backgroundColor: ['#3B936E', '#E0E0E0'],
                borderWidth: 0,
                cutout: '75%'
            }]
        },
        options: { responsive: true, plugins: { tooltip: { enabled: false } } }
    });

    // Pie Chart
    new Chart(document.getElementById('pieChart').getContext('2d'), {
        type: 'pie',
        data: {
            labels: ['Organic', 'Plastic', 'E-Waste'],
            datasets: [{
                data: [45, 30, 25],
                backgroundColor: ['#3B936E', '#10B981', '#6EE7B7'],
                borderWidth: 0
            }]
        },
        options: { responsive: true, plugins: { legend: { position: 'bottom', labels: { boxWidth: 10, font: {size: 10} } } } }
    });

    // Add Worker Logic (Frontend Mock)
    const form = document.getElementById('add-worker-form');
    const tableBody = document.querySelector('#workers-table tbody');
    const workerCountEl = document.getElementById('worker-count');
    let currentWorkerCount = parseInt(workerCountEl.innerText);

    form.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const name = document.getElementById('w-name').value;
        const age = document.getElementById('w-age').value;
        const location = document.getElementById('w-location').value;

        // Create new row
        const newRow = document.createElement('tr');
        newRow.innerHTML = `
            <td>${name}</td>
            <td>${age}</td>
            <td>${location}</td>
            <td><span style="color: #10B981;">● Active</span></td>
        `;

        // Prepend to top of table
        tableBody.insertBefore(newRow, tableBody.firstChild);

        // Update count
        currentWorkerCount++;
        workerCountEl.innerText = currentWorkerCount;

        // Reset form
        form.reset();
        
        // Brief highlight animation
        newRow.style.backgroundColor = 'rgba(16, 185, 129, 0.1)';
        setTimeout(() => { newRow.style.backgroundColor = 'transparent'; }, 1000);
    });
    
    // Tab Switching Logic
    window.switchTab = function(tabName) {
        document.getElementById('tab-dashboard').classList.remove('active');
        document.getElementById('tab-appoint').classList.remove('active');
        document.getElementById('tab-' + tabName).classList.add('active');

        if(tabName === 'dashboard') {
            document.getElementById('view-dashboard').style.display = 'block';
            document.getElementById('view-appoint').style.display = 'none';
        } else {
            document.getElementById('view-dashboard').style.display = 'none';
            document.getElementById('view-appoint').style.display = 'block';
        }
    };
});
</script>
{% endblock %}

``

## core\views.py
``python
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == 'POST':
        role = request.POST.get('role')
        if role == 'citizen':
            return redirect('citizen_dashboard')
        elif role == 'worker':
            return redirect('worker_dashboard')
        elif role == 'admin':
            return redirect('admin_dashboard')
    return render(request, 'core/login.html')

def citizen_dashboard(request):
    # Mock data for citizen dashboard
    context = {
        'recent_request': {
            'type': 'Plastic',
            'date': '2026-04-26',
            'time': '10:00 AM - 12:00 PM',
            'status': 'Pending'
        }
    }
    return render(request, 'core/citizen_dashboard.html', context)

def worker_dashboard(request):
    # Mock data for worker dashboard
    context = {
        'tasks': [
            {
                'id': 1,
                'customer_name': 'John Doe',
                'type': 'Organic',
                'date': '2026-04-26',
                'location': '123 Main Street',
                'status': 'Assigned'
            },
            {
                'id': 2,
                'customer_name': 'Jane Smith',
                'type': 'Recyclable',
                'date': '2026-04-27',
                'location': '789 Oak Avenue',
                'status': 'Assigned'
            }
        ]
    }
    return render(request, 'core/worker_dashboard.html', context)

def admin_dashboard(request):
    # Mock data for admin dashboard analytics
    context = {
        'total_requests': 145,
        'completed_pickups': 120,
        'active_workers': 12,
        'workers': [
            {'name': 'John Doe', 'age': 32, 'location': 'Downtown'},
            {'name': 'Sarah Smith', 'age': 28, 'location': 'Uptown'},
        ]
    }
    return render(request, 'core/admin_dashboard.html', context)

``

