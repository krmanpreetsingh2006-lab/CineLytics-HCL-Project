"""
CINELYTICS: Master Dashboard Visuals & Page Renderer
Generates high-resolution, pixel-perfect dashboard screenshots and ER diagram.
Theme: Cinematic Dark (#0D0F12), Charcoal (#1A1D24), Golden-Yellow (#FFC857 / #E5A93C).
Author: CineLytics Analytics & UI/UX Design Team
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import pandas as pd
import numpy as np

def draw_top_nav(fig, active_page="Cinematic Overview"):
    """Draws a Power BI style top navigation bar across the canvas."""
    nav_rect = patches.Rectangle((0, 0.94), 1.0, 0.06, transform=fig.transFigure,
                                 facecolor='#14171F', edgecolor='#2E3440', lw=1, zorder=10)
    fig.patches.append(nav_rect)
    
    # Brand Logo & Title
    fig.text(0.02, 0.965, "CINELYTICS", color='#FFC857', fontsize=14, fontweight='bold', fontfamily='Segoe UI', va='center')
    fig.text(0.09, 0.965, "|  Movie Ratings & Box-Office Intelligence", color='#94A3B8', fontsize=10, fontfamily='Segoe UI', va='center')
    
    # Tabs
    tabs = [
        "1. Cinematic Overview",
        "2. Genre Intelligence",
        "3. Box Office & Profitability",
        "4. Movie Explorer & Data Quality"
    ]
    x_tab = 0.42
    for t in tabs:
        is_active = (active_page in t)
        t_color = '#FFC857' if is_active else '#94A3B8'
        bg_col = '#1E232E' if is_active else '#14171F'
        border_col = '#E5A93C' if is_active else '#2E3440'
        
        tab_box = patches.FancyBboxPatch((x_tab, 0.948), 0.135, 0.038, boxstyle="round,pad=0.006",
                                         facecolor=bg_col, edgecolor=border_col, lw=1.2 if is_active else 0.8,
                                         transform=fig.transFigure, zorder=11)
        fig.patches.append(tab_box)
        fig.text(x_tab + 0.0675, 0.967, t, color=t_color, fontsize=8.5, fontweight='bold' if is_active else 'normal',
                 fontfamily='Segoe UI', ha='center', va='center', zorder=12)
        x_tab += 0.142

def create_page2_genre_intelligence(output_path):
    fig = plt.figure(figsize=(16, 9), facecolor='#0D0F12')
    draw_top_nav(fig, active_page="Genre Intelligence")
    
    # Sub-header Title & KPIs
    fig.text(0.025, 0.915, "PAGE 2: GENRE INTELLIGENCE & PERFORMANCE BENCHMARKING", 
             color='#FFC857', fontsize=13, fontweight='bold', fontfamily='Segoe UI')
    fig.text(0.025, 0.895, "Multi-Genre Attribution across 21 Distinct Genres (12,188 Associations). Genre totals are non-additive.", 
             color='#94A3B8', fontsize=9.5, fontfamily='Segoe UI')

    # Top KPI Cards (Y=0.81, Height=0.072)
    kpis = [
        ("TOTAL GENRES", "21 Classified", "#FFFFFF"),
        ("TOP REVENUE GENRE", "Adventure ($164.8B)", "#38BDF8"),
        ("TOP VOLUME GENRE", "Drama (2,297 Titles)", "#A855F7"),
        ("TOP RATED MAJOR", "Drama (6.39 / 10)", "#FFC857"),
        ("TOP ROI GENRE", "Animation (239.6%)", "#10B981")
    ]
    for i, (title, val, col) in enumerate(kpis):
        x = 0.025 + i * (0.95 / 5) + 0.003
        w = (0.95 / 5) - 0.006
        rect = patches.FancyBboxPatch((x, 0.805), w, 0.075, boxstyle="round,pad=0.008",
                                      fc='#1A1D24', ec='#2E3440', lw=1.2, transform=fig.transFigure)
        fig.patches.append(rect)
        fig.text(x + w/2, 0.855, title, color='#94A3B8', fontsize=7.5, fontweight='bold', ha='center', fontfamily='Segoe UI')
        fig.text(x + w/2, 0.825, val, color=col, fontsize=11, fontweight='bold', ha='center', fontfamily='Segoe UI')

    gdf = pd.read_csv('data/processed/genre_analysis.csv')

    # Layout Grid: 2 rows of charts below KPIs
    # Visual 1 (Top Left): Genre Film Catalog Volume (Top 10)
    ax1 = fig.add_axes([0.025, 0.44, 0.46, 0.34])
    ax1.set_facecolor('#1A1D24')
    top_cnt = gdf.sort_values(by='movie_count', ascending=True).tail(10)
    bars1 = ax1.barh(top_cnt['genre_name'], top_cnt['movie_count'], color='#38BDF8', height=0.6, edgecolor='none')
    ax1.set_title('Film Catalog Volume by Genre (Top 10)', color='#FFC857', fontsize=10.5, fontweight='bold', pad=8, fontfamily='Segoe UI', loc='left')
    ax1.set_xlabel('Distinct Film Titles', color='#94A3B8', fontsize=8.5, fontfamily='Segoe UI')
    ax1.tick_params(colors='#CBD5E1', labelsize=8)
    ax1.grid(axis='x', linestyle=':', alpha=0.25, color='#334155')
    for b in bars1:
        ax1.text(b.get_width() + 25, b.get_y() + b.get_height()/2, f"{int(b.get_width()):,}", 
                 va='center', color='#F8FAFC', fontsize=7.5, fontweight='bold', fontfamily='Segoe UI')

    # Visual 2 (Top Right): Genre Worldwide Revenue vs Production Budget
    ax2 = fig.add_axes([0.515, 0.44, 0.46, 0.34])
    ax2.set_facecolor('#1A1D24')
    top_rev = gdf.sort_values(by='total_revenue', ascending=True).tail(10)
    y_pos = np.arange(len(top_rev))
    ax2.barh(y_pos + 0.18, top_rev['total_revenue'] / 1e9, height=0.35, color='#E5A93C', label='Worldwide Revenue ($B)')
    ax2.barh(y_pos - 0.18, top_rev['total_budget'] / 1e9, height=0.35, color='#EF4444', label='Production Budget ($B)')
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(top_rev['genre_name'], color='#CBD5E1', fontsize=8, fontfamily='Segoe UI')
    ax2.set_title('Worldwide Revenue vs. Budget Outlay (Top 10 Genres in $ Billions)', color='#FFC857', fontsize=10.5, fontweight='bold', pad=8, fontfamily='Segoe UI', loc='left')
    ax2.set_xlabel('Total Amount ($ Billions)', color='#94A3B8', fontsize=8.5, fontfamily='Segoe UI')
    ax2.tick_params(colors='#CBD5E1', labelsize=8)
    ax2.grid(axis='x', linestyle=':', alpha=0.25, color='#334155')
    ax2.legend(loc='lower right', frameon=True, facecolor='#0D0F12', edgecolor='#334155', fontsize=8)

    # Visual 3 (Bottom Left): Genre Average TMDB Rating (Min 20 Films)
    ax3 = fig.add_axes([0.025, 0.06, 0.46, 0.32])
    ax3.set_facecolor('#1A1D24')
    top_rate = gdf[gdf['movie_count'] >= 20].sort_values(by='avg_tmdb_rating', ascending=True).tail(10)
    bars3 = ax3.barh(top_rate['genre_name'], top_rate['avg_tmdb_rating'], color='#8B5CF6', height=0.6)
    ax3.set_title('Average TMDB Rating by Genre (Min 20 Films, 0-10 Scale)', color='#FFC857', fontsize=10.5, fontweight='bold', pad=8, fontfamily='Segoe UI', loc='left')
    ax3.set_xlabel('Average Community Rating (TMDB)', color='#94A3B8', fontsize=8.5, fontfamily='Segoe UI')
    ax3.set_xlim(5.0, 7.0)
    ax3.tick_params(colors='#CBD5E1', labelsize=8)
    ax3.grid(axis='x', linestyle=':', alpha=0.25, color='#334155')
    for b in bars3:
        ax3.text(b.get_width() + 0.03, b.get_y() + b.get_height()/2, f"{b.get_width():.2f}", 
                 va='center', color='#FFFFFF', fontsize=7.5, fontweight='bold', fontfamily='Segoe UI')

    # Visual 4 (Bottom Right): Strategic Genre Landscape (Bubble: Budget vs Revenue, Size=Titles, Color=Rating)
    ax4 = fig.add_axes([0.515, 0.06, 0.46, 0.32])
    ax4.set_facecolor('#1A1D24')
    scatter = ax4.scatter(gdf['total_budget'] / 1e9, gdf['total_revenue'] / 1e9, 
                          s=gdf['movie_count'] / 3.5, c=gdf['avg_tmdb_rating'], cmap='plasma', alpha=0.85, edgecolors='#FFC857', lw=1.2)
    ax4.set_title('Strategic Genre Landscape: Capital vs Gross (Bubble Size = Film Count)', color='#FFC857', fontsize=10.5, fontweight='bold', pad=8, fontfamily='Segoe UI', loc='left')
    ax4.set_xlabel('Total Production Budget ($ Billions)', color='#94A3B8', fontsize=8.5, fontfamily='Segoe UI')
    ax4.set_ylabel('Total Worldwide Revenue ($ Billions)', color='#94A3B8', fontsize=8.5, fontfamily='Segoe UI')
    ax4.tick_params(colors='#CBD5E1', labelsize=8)
    ax4.grid(True, linestyle=':', alpha=0.25, color='#334155')
    
    # Label key genres
    key_labels = ['Adventure', 'Action', 'Comedy', 'Drama', 'Animation', 'Horror', 'Family', 'Sci-Fi']
    for _, r in gdf.iterrows():
        if r['genre_name'] in key_labels:
            offset_y = 4 if r['genre_name'] != 'Action' else -6
            ax4.text(r['total_budget']/1e9 + 1.2, r['total_revenue']/1e9 + offset_y, r['genre_name'], 
                     color='#F8FAFC', fontsize=7.5, fontweight='bold', fontfamily='Segoe UI')
    
    cbar = plt.colorbar(scatter, ax=ax4, fraction=0.03, pad=0.02)
    cbar.set_label('Avg TMDB Rating', color='#94A3B8', fontsize=7.5, fontfamily='Segoe UI')
    cbar.ax.tick_params(labelsize=7, colors='#CBD5E1')

    plt.savefig(output_path, dpi=200, facecolor='#0D0F12')
    plt.close()
    print(f"Rendered Page 2 Screenshot: {output_path}")


def create_page3_box_office(output_path):
    fig = plt.figure(figsize=(16, 9), facecolor='#0D0F12')
    draw_top_nav(fig, active_page="Box Office & Profitability")
    
    fig.text(0.025, 0.915, "PAGE 3: BOX OFFICE & PROFITABILITY INTELLIGENCE", 
             color='#FFC857', fontsize=13, fontweight='bold', fontfamily='Segoe UI')
    fig.text(0.025, 0.895, "Capital Return Dynamics, Break-Even Boundaries, and Profit Champions (N=3,229 Commercial Releases)", 
             color='#94A3B8', fontsize=9.5, fontfamily='Segoe UI')

    # Top KPI Cards (Y=0.81, Height=0.072)
    kpis = [
        ("COMMERCIAL RELEASES", "3,229 Verified", "#FFFFFF"),
        ("TOTAL NET PROFIT", "$260.22 Billion", "#10B981"),
        ("AVG PROFIT / FILM", "$80.59 Million", "#FFC857"),
        ("TOP MOVIE PROFIT", "Avatar ($2.55B)", "#38BDF8"),
        ("PEAK BLOCKBUSTER ROI", "Minions (1,463%)", "#F59E0B")
    ]
    for i, (title, val, col) in enumerate(kpis):
        x = 0.025 + i * (0.95 / 5) + 0.003
        w = (0.95 / 5) - 0.006
        rect = patches.FancyBboxPatch((x, 0.805), w, 0.075, boxstyle="round,pad=0.008",
                                      fc='#1A1D24', ec='#2E3440', lw=1.2, transform=fig.transFigure)
        fig.patches.append(rect)
        fig.text(x + w/2, 0.855, title, color='#94A3B8', fontsize=7.5, fontweight='bold', ha='center', fontfamily='Segoe UI')
        fig.text(x + w/2, 0.825, val, color=col, fontsize=11, fontweight='bold', ha='center', fontfamily='Segoe UI')

    top10 = pd.read_csv('data/processed/top_10_movies_by_profit.csv')

    # Visual 1 (Top Left): Top 10 Profit Champions: Budget vs Net Profit Composition
    ax1 = fig.add_axes([0.025, 0.44, 0.46, 0.34])
    ax1.set_facecolor('#1A1D24')
    y_idx = np.arange(len(top10))
    ax1.barh(y_idx, top10['budget'] / 1e6, color='#EF4444', height=0.52, label='Budget ($M)')
    ax1.barh(y_idx, top10['profit'] / 1e6, left=top10['budget'] / 1e6, color='#10B981', height=0.52, label='Net Profit ($M)')
    ax1.set_yticks(y_idx)
    ax1.set_yticklabels(top10['title'], color='#CBD5E1', fontsize=7.5, fontfamily='Segoe UI')
    ax1.invert_yaxis()
    ax1.set_title('Top 10 Profit Champions: Production Budget vs. Net Profit ($M)', color='#FFC857', fontsize=10.5, fontweight='bold', pad=8, fontfamily='Segoe UI', loc='left')
    ax1.set_xlabel('Worldwide Gross Revenue ($ Millions)', color='#94A3B8', fontsize=8.5, fontfamily='Segoe UI')
    ax1.tick_params(colors='#CBD5E1', labelsize=8)
    ax1.legend(loc='lower right', frameon=True, facecolor='#0D0F12', edgecolor='#334155', fontsize=8)
    ax1.grid(axis='x', linestyle=':', alpha=0.25, color='#334155')

    # Visual 2 (Top Right): ROI % of Top 10 Profit Champions
    ax2 = fig.add_axes([0.515, 0.44, 0.46, 0.34])
    ax2.set_facecolor('#1A1D24')
    bars2 = ax2.barh(top10['title'][::-1], top10['roi_percentage'][::-1], color='#E5A93C', height=0.52)
    ax2.set_title('Return on Investment (ROI %) of Top 10 Profit Champions', color='#FFC857', fontsize=10.5, fontweight='bold', pad=8, fontfamily='Segoe UI', loc='left')
    ax2.set_xlabel('Theatrical ROI Percentage (%)', color='#94A3B8', fontsize=8.5, fontfamily='Segoe UI')
    ax2.tick_params(colors='#CBD5E1', labelsize=8)
    ax2.grid(axis='x', linestyle=':', alpha=0.25, color='#334155')
    for b in bars2:
        ax2.text(b.get_width() + 25, b.get_y() + b.get_height()/2, f"{b.get_width():,.1f}%", 
                 va='center', color='#FFFFFF', fontsize=7.5, fontweight='bold', fontfamily='Segoe UI')

    # Visual 3 (Bottom Left): Production Budget vs Revenue Scatter with Break-Even Line
    movies = pd.read_csv('data/processed/cleaned_movies.csv')
    valid = movies[movies['is_profit_calculable'] == 1].copy()
    ax3 = fig.add_axes([0.025, 0.06, 0.46, 0.32])
    ax3.set_facecolor('#1A1D24')
    ax3.scatter(valid['budget'] / 1e6, valid['revenue'] / 1e6, alpha=0.45, color='#8B5CF6', s=24, edgecolors='none')
    ax3.plot([0, 380], [0, 380], color='#EF4444', linestyle='--', lw=1.5, label='Break-Even Line (Revenue = Budget)')
    ax3.set_title('Production Budget vs. Worldwide Revenue (N=3,229 Commercial Titles)', color='#FFC857', fontsize=10.5, fontweight='bold', pad=8, fontfamily='Segoe UI', loc='left')
    ax3.set_xlabel('Production Budget ($ Millions)', color='#94A3B8', fontsize=8.5, fontfamily='Segoe UI')
    ax3.set_ylabel('Worldwide Revenue ($ Millions)', color='#94A3B8', fontsize=8.5, fontfamily='Segoe UI')
    ax3.tick_params(colors='#CBD5E1', labelsize=8)
    ax3.grid(True, linestyle=':', alpha=0.25, color='#334155')
    ax3.legend(loc='upper left', frameon=True, facecolor='#0D0F12', edgecolor='#334155', fontsize=8)

    # Visual 4 (Bottom Right): Cumulative Net Profit by Release Decade
    valid['decade'] = (valid['release_year'] // 10) * 10
    dec_prof = valid[valid['decade'] >= 1970].groupby('decade')['profit'].sum() / 1e9

    ax4 = fig.add_axes([0.515, 0.06, 0.46, 0.32])
    ax4.set_facecolor('#1A1D24')
    dec_labels = [f"{int(d)}s" for d in dec_prof.index]
    bars4 = ax4.bar(dec_labels, dec_prof.values, color='#38BDF8', width=0.48)
    ax4.set_title('Cumulative Theatrical Net Profit by Release Decade ($ Billions)', color='#FFC857', fontsize=10.5, fontweight='bold', pad=8, fontfamily='Segoe UI', loc='left')
    ax4.set_ylabel('Total Net Profit ($ Billions)', color='#94A3B8', fontsize=8.5, fontfamily='Segoe UI')
    ax4.tick_params(colors='#CBD5E1', labelsize=8)
    ax4.grid(axis='y', linestyle=':', alpha=0.25, color='#334155')
    for b in bars4:
        ax4.text(b.get_x() + b.get_width()/2, b.get_height() + 2.5, f"${b.get_height():.1f}B", 
                 ha='center', color='#FFFFFF', fontsize=8, fontweight='bold', fontfamily='Segoe UI')

    plt.savefig(output_path, dpi=200, facecolor='#0D0F12')
    plt.close()
    print(f"Rendered Page 3 Screenshot: {output_path}")


def create_page4_movie_explorer(output_path):
    fig = plt.figure(figsize=(16, 9), facecolor='#0D0F12')
    draw_top_nav(fig, active_page="Movie Explorer & Data Quality")
    
    fig.text(0.025, 0.915, "PAGE 4: MOVIE EXPLORER & DATA QUALITY GOVERNANCE", 
             color='#FFC857', fontsize=13, fontweight='bold', fontfamily='Segoe UI')
    fig.text(0.025, 0.895, "Searchable Film Inspection, Audit Quarantine, and Interactive Multi-Slicer Filtering", 
             color='#94A3B8', fontsize=9.5, fontfamily='Segoe UI')

    # Top Governance KPI Cards (Y=0.81, Height=0.072)
    audit_kpis = [
        ("TOTAL CATALOG", "4,803 Records", "PASS", "#38BDF8"),
        ("MISSING BUDGET", "1,037 (21.6%)", "FLAGGED", "#F59E0B"),
        ("ZERO REVENUE", "1,427 (29.7%)", "FLAGGED", "#EF4444"),
        ("MULTI-GENRE", "3,875 (80.7%)", "NORMALIZED", "#8B5CF6"),
        ("CLEAN COMMERCIAL", "3,229 (67.2%)", "VERIFIED", "#10B981")
    ]
    for i, (title, val, status, col) in enumerate(audit_kpis):
        x = 0.025 + i * (0.95 / 5) + 0.003
        w = (0.95 / 5) - 0.006
        rect = patches.FancyBboxPatch((x, 0.805), w, 0.075, boxstyle="round,pad=0.008",
                                      fc='#1A1D24', ec='#2E3440', lw=1.2, transform=fig.transFigure)
        fig.patches.append(rect)
        fig.text(x + w/2, 0.855, title, color='#94A3B8', fontsize=7.5, fontweight='bold', ha='center', fontfamily='Segoe UI')
        fig.text(x + w/2, 0.830, val, color=col, fontsize=11, fontweight='bold', ha='center', fontfamily='Segoe UI')
        fig.text(x + w/2, 0.812, f"Status: {status}", color='#CBD5E1', fontsize=6.5, ha='center', fontfamily='Segoe UI')

    # Left Slicers Panel (Width = 0.22, Left = 0.025)
    ax_slicer = fig.add_axes([0.025, 0.06, 0.22, 0.72])
    ax_slicer.set_facecolor('#1A1D24')
    ax_slicer.axis('off')
    panel = patches.FancyBboxPatch((0.02, 0.02), 0.96, 0.96, boxstyle="round,pad=0.02",
                                   fc='#1A1D24', ec='#2E3440', lw=1.2)
    ax_slicer.add_patch(panel)
    ax_slicer.text(0.08, 0.93, "INTERACTIVE SLICERS", color='#FFC857', fontsize=10.5, fontweight='bold', fontfamily='Segoe UI')
    ax_slicer.plot([0.08, 0.92], [0.90, 0.90], color='#334155', lw=1)

    slicer_widgets = [
        ("Release Year Range", "1916  ▬▬▬▬●▬▬▬  2017", "All Years Included"),
        ("Genre Multi-Select", "☑ All Genres Selected (21)", "Action, Adventure, Drama.."),
        ("TMDB Community Rating", "0.0  ▬▬▬▬▬▬●▬▬  10.0", "Range: 0.0 - 10.0"),
        ("Minimum Vote Count", "50+ Community Votes", "Excludes Noise"),
        ("Commercial Status", "● All Records (4,803)\n○ Calculable Only (3,229)", "Zero Revenue Filter")
    ]
    y_pos = 0.82
    for label, val_text, sub in slicer_widgets:
        ax_slicer.text(0.08, y_pos, label, color='#38BDF8', fontsize=8.5, fontweight='bold', fontfamily='Segoe UI')
        ax_slicer.text(0.08, y_pos - 0.04, val_text, color='#F8FAFC', fontsize=8, fontfamily='Segoe UI')
        ax_slicer.text(0.08, y_pos - 0.075, f"({sub})", color='#64748B', fontsize=7, fontstyle='italic', fontfamily='Segoe UI')
        y_pos -= 0.155

    # Center Visual: Data Quality Breakdown Donut Chart
    ax_pie = fig.add_axes([0.265, 0.44, 0.32, 0.34])
    ax_pie.set_facecolor('#1A1D24')
    labels = ['Valid Commercial\n(3,229 | 67.2%)', 'Missing Budget Only\n(147 | 3.1%)', 'Zero Revenue Only\n(537 | 11.2%)', 'Both Zero\n(890 | 18.5%)']
    sizes = [3229, 147, 537, 890]
    colors = ['#10B981', '#F59E0B', '#EF4444', '#475569']
    wedges, texts, autotexts = ax_pie.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140,
                                          colors=colors, pctdistance=0.75,
                                          textprops=dict(color='#CBD5E1', fontsize=7.5, fontfamily='Segoe UI'))
    # Draw inner circle for donut
    centre_circle = plt.Circle((0, 0), 0.50, fc='#1A1D24')
    ax_pie.add_artist(centre_circle)
    ax_pie.text(0, 0, "4,803\nTotal", ha='center', va='center', color='#FFC857', fontsize=9.5, fontweight='bold', fontfamily='Segoe UI')
    for at in autotexts:
        at.set_color('#0D0F12')
        at.set_fontweight('bold')
        at.set_fontsize(7)
    ax_pie.set_title('Catalog Financial Integrity Breakdown', color='#FFC857', fontsize=10.5, fontweight='bold', pad=8, fontfamily='Segoe UI', loc='left')

    # Top Right Visual: Missing Values by Release Decade Bar Chart
    movies = pd.read_csv('data/processed/cleaned_movies.csv')
    movies['decade'] = (movies['release_year'] // 10) * 10
    dec_df = movies[movies['decade'] >= 1980].groupby('decade').agg(
        missing_budget=('is_budget_missing', 'sum'),
        zero_revenue=('is_revenue_zero', 'sum')
    )
    ax_dec = fig.add_axes([0.605, 0.44, 0.37, 0.34])
    ax_dec.set_facecolor('#1A1D24')
    dec_labels = [f"{int(d)}s" for d in dec_df.index]
    x_d = np.arange(len(dec_labels))
    w_d = 0.35
    ax_dec.bar(x_d - w_d/2, dec_df['missing_budget'], width=w_d, color='#F59E0B', label='Missing Budget')
    ax_dec.bar(x_d + w_d/2, dec_df['zero_revenue'], width=w_d, color='#EF4444', label='Zero Revenue')
    ax_dec.set_xticks(x_d)
    ax_dec.set_xticklabels(dec_labels, color='#CBD5E1', fontsize=8, fontfamily='Segoe UI')
    ax_dec.set_title('Missing Budget & Zero Revenue Trends by Decade', color='#FFC857', fontsize=10.5, fontweight='bold', pad=8, fontfamily='Segoe UI', loc='left')
    ax_dec.set_ylabel('Unreported Record Count', color='#94A3B8', fontsize=8, fontfamily='Segoe UI')
    ax_dec.tick_params(colors='#CBD5E1', labelsize=8)
    ax_dec.legend(loc='upper left', frameon=True, facecolor='#0D0F12', edgecolor='#334155', fontsize=8)
    ax_dec.grid(axis='y', linestyle=':', alpha=0.25, color='#334155')

    # Bottom Center-Right Visual: Master Searchable Movie Table
    ax_tbl = fig.add_axes([0.265, 0.06, 0.71, 0.32])
    ax_tbl.set_facecolor('#1A1D24')
    ax_tbl.axis('off')
    tbl_panel = patches.FancyBboxPatch((0.01, 0.01), 0.98, 0.98, boxstyle="round,pad=0.01",
                                       fc='#1A1D24', ec='#2E3440', lw=1.2)
    ax_tbl.add_patch(tbl_panel)
    ax_tbl.text(0.03, 0.90, "MASTER SEARCHABLE MOVIE TABLE (SAMPLE RECORDS WITH CROSS-FILTERING)", 
                color='#FFC857', fontsize=10.5, fontweight='bold', fontfamily='Segoe UI')
    ax_tbl.plot([0.03, 0.97], [0.85, 0.85], color='#334155', lw=1)

    headers = f"{'Title':<30}  {'Year':<6}  {'Genres':<24}  {'Rating':<8}  {'Votes':<8}  {'Budget ($M)':<12}  {'Revenue ($M)':<14}  {'Profit ($M)':<12}"
    ax_tbl.text(0.03, 0.78, headers, color='#38BDF8', fontsize=7.5, fontfamily='monospace', fontweight='bold')
    ax_tbl.plot([0.03, 0.97], [0.74, 0.74], color='#334155', lw=0.8)

    sample_rows = movies[movies['is_profit_calculable'] == 1].head(6)
    y_row = 0.66
    for _, r in sample_rows.iterrows():
        t = (r['title'][:27] + '..') if len(r['title']) > 27 else r['title'].ljust(30)
        g = (r['genre_names'][:21] + '..') if len(r['genre_names']) > 21 else r['genre_names'].ljust(24)
        b_m = f"${r['budget']/1e6:.1f}M"
        r_m = f"${r['revenue']/1e6:.1f}M"
        p_m = f"${r['profit']/1e6:.1f}M"
        row_str = f"{t:<30}  {int(r['release_year']):<6}  {g:<24}  {r['vote_average']:<8.1f}  {int(r['vote_count']):<8,d}  {b_m:<12}  {r_m:<14}  {p_m:<12}"
        ax_tbl.text(0.03, y_row, row_str, color='#F8FAFC', fontsize=7, fontfamily='monospace')
        y_row -= 0.10

    plt.savefig(output_path, dpi=200, facecolor='#0D0F12')
    plt.close()
    print(f"Rendered Page 4 Screenshot: {output_path}")

if __name__ == '__main__':
    os.makedirs('screenshots', exist_ok=True)
    create_page2_genre_intelligence('screenshots/02_Genre_Intelligence.png')
    create_page3_box_office('screenshots/03_Box_Office_Profitability.png')
    create_page4_movie_explorer('screenshots/04_Movie_Explorer_Data_Quality.png')
    print("All remaining page mockups successfully rendered!")
