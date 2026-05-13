import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# Set up figure with dark background for better visibility
fig, axes = plt.subplots(2, 2, figsize=(20, 16))
fig.patch.set_facecolor('white')

# Colors
colors = {
    'user': '#3498db',
    'test': '#2ecc71',
    'result': '#e74c3c',
    'theme': '#9b59b6',
    'ticket': '#f39c12',
    'variant': '#1abc9c',
    'session': '#34495e',
    'data': '#95a5a6',
    'arrow': '#2c3e50'
}

# ============ DIAGRAM 1: Database Schema (PostgreSQL) ============
ax1 = axes[0, 0]
ax1.set_xlim(0, 10)
ax1.set_ylim(0, 10)
ax1.set_title('Database Schema Structure (PostgreSQL)', fontsize=14, fontweight='bold')
ax1.axis('off')

# Draw tables as boxes
tables = [
    (5, 9, 'users', colors['user']),
    (1, 7, 'themes', colors['theme']),
    (3.5, 7, 'tickets', colors['ticket']),
    (6, 7, 'tests', colors['test']),
    (8.5, 7, 'variants', colors['variant']),
    (1, 4, 'results', colors['result']),
    (3.5, 4, 'test_sheets', colors['test']),
    (6, 4, 'user_sessions', colors['session']),
    (8.5, 4, 'data', colors['data']),
]

for x, y, name, color in tables:
    rect = FancyBboxPatch((x-0.6, y-0.3), 1.2, 0.6, boxstyle="round,pad=0.05", 
                          facecolor=color, edgecolor='black', linewidth=2)
    ax1.add_patch(rect)
    ax1.text(x, y, name, ha='center', va='center', fontsize=10, fontweight='bold', color='white')

# Draw relationships with arrows
arrows = [
    ((5, 8.7), (6, 7.3), '1:N'),
    ((5, 8.7), (3.5, 7.3), '1:N'),
    ((5, 8.7), (1, 7.3), '1:N'),
    ((8.5, 6.7), (6, 7.3), 'N:1'),
    ((1, 3.7), (3.5, 4.3), '1:N'),
    ((3.5, 3.7), (6, 4.3), 'N:1'),
    ((1, 3.7), (5, 4.3), 'N:1'),
    ((6, 3.7), (5, 4.3), 'N:1'),
]

for start, end, label in arrows:
    ax1.annotate('', xy=end, xytext=start, arrowprops=dict(arrowstyle='->', color=colors['arrow'], lw=1.5))
    mid_x = (start[0] + end[0]) / 2
    mid_y = (start[1] + end[1]) / 2
    ax1.text(mid_x, mid_y, label, fontsize=8, ha='center', va='center', 
             bbox=dict(boxstyle='round', facecolor='white', edgecolor='gray', alpha=0.8))

# ============ DIAGRAM 2: MongoDB Schema ============
ax2 = axes[0, 1]
ax2.set_xlim(0, 10)
ax2.set_ylim(0, 10)
ax2.set_title('Database Schema Structure (MongoDB)', fontsize=14, fontweight='bold')
ax2.axis('off')

# MongoDB collections (embedded documents)
mongo_collections = [
    (5, 9, 'users', colors['user'], 'Same as SQL'),
    (1, 7, 'themes', colors['theme'], 'Same as SQL'),
    (3.5, 7, 'tickets', colors['ticket'], 'Same as SQL'),
    (6, 7, 'tests', colors['test'], 'Has variants[] array'),
    (1, 4, 'results', colors['result'], 'Has test_sheets[]'),
    (6, 4, 'user_sessions', colors['session'], 'Same as SQL'),
    (8.5, 4, 'data', colors['data'], 'Key-value store'),
]

for x, y, name, color, note in mongo_collections:
    rect = FancyBboxPatch((x-0.7, y-0.4), 1.4, 0.8, boxstyle="round,pad=0.05", 
                          facecolor=color, edgecolor='black', linewidth=2)
    ax2.add_patch(rect)
    ax2.text(x, y+0.15, name, ha='center', va='center', fontsize=10, fontweight='bold', color='white')
    ax2.text(x, y-0.25, note, ha='center', va='center', fontsize=8, color='#2c3e50')

# Arrow showing embedded documents
ax2.annotate('', xy=(5.3, 7.5), xytext=(4.5, 7.8), 
             arrowprops=dict(arrowstyle='->', color='red', lw=2))
ax2.text(4.9, 7.7, 'variants\nembedded', fontsize=7, color='red', ha='center')

ax2.annotate('', xy=(2.3, 4.5), xytext=(1.7, 4.8), 
             arrowprops=dict(arrowstyle='->', color='red', lw=2))
ax2.text(2, 4.7, 'sheets\nembedded', fontsize=7, color='red', ha='center')

# ============ DIAGRAM 3: User State Machine ============
ax3 = axes[1, 0]
ax3.set_xlim(0, 10)
ax3.set_ylim(0, 10)
ax3.set_title('User State Machine', fontsize=14, fontweight='bold')
ax3.axis('off')

# User states
user_states = [
    (5, 9, 'NEW_USER\n(Registered)', '#bdc3c7'),
    (2, 7, 'WAITING_ACTIVATION\n(Obuna sotib olgan)', '#f39c12'),
    (5, 7, 'ACTIVE\n(Ishtiq qilmoqda)', colors['user']),
    (8, 7, 'SUBSCRIPTION_EXPIRED\n(Muddati tugagan)', '#e74c3c'),
    (2, 4, 'DEVICE_CONFLICT\n(Boshqa qurilmada)', '#9b59b6'),
    (5, 4, 'LOGGED_IN\n(Tizimga kirgan)', colors['test']),
    (8, 4, 'LOGGED_OUT\n(Tizimdan chiqqan)', colors['session']),
    (5, 1, 'BLOCKED\n(Admin tomonidan)', '#2c3e50'),
]

for x, y, state, color in user_states:
    rect = FancyBboxPatch((x-0.9, y-0.4), 1.8, 0.8, boxstyle="round,pad=0.05", 
                          facecolor=color, edgecolor='black', linewidth=2)
    ax3.add_patch(rect)
    ax3.text(x, y, state, ha='center', va='center', fontsize=8, fontweight='bold', color='white')

# State transitions
transitions = [
    ((5, 8.6), (5, 7.4), 'Login + Valid'),
    ((5, 8.6), (2, 7.4), 'No obuna'),
    ((2, 6.6), (5, 7.4), 'Obuna activated'),
    ((5, 6.6), (8, 6.4), 'Expired'),
    ((8, 6.6), (5, 7.4), 'Reactivate'),
    ((5, 6.6), (2, 4.4), 'Other device'),
    ((2, 3.6), (5, 3.6), 'Force login'),
    ((5, 3.6), (8, 3.6), 'Logout'),
    ((8, 3.6), (5, 3.6), 'Login'),
    ((2, 3.6), (5, 1.4), 'Admin block'),
    ((5, 7.4), (5, 1.4), 'Admin block'),
]

for start, end, label in transitions:
    ax3.annotate('', xy=end, xytext=start, arrowprops=dict(arrowstyle='->', color=colors['arrow'], lw=1))

# ============ DIAGRAM 4: Test State Machine ============
ax4 = axes[1, 1]
ax4.set_xlim(0, 10)
ax4.set_ylim(0, 10)
ax4.set_title('Test State Machine', fontsize=14, fontweight='bold')
ax4.axis('off')

# Test states
test_states = [
    (5, 9, 'NOT_STARTED\n(Test boshlanmagan)', '#bdc3c7'),
    (2, 7, 'IN_PROGRESS\n(Test davom etmoqda)', colors['test']),
    (5, 7, 'ANSWERED\n(Javob berilgan)', colors['ticket']),
    (8, 7, 'FINISHED\n(Tugatilgan)', colors['result']),
    (2, 4, 'EXAM_FAILED_3_ERRORS\n(3 ta xato)', '#e74c3c'),
    (5, 4, 'EXAM_FAILED_TIMEOUT\n(Vaqt tugadi)', '#e74c3c'),
    (8, 4, 'EXAM_PASSED\n(Imtihon otdi)', colors['test']),
    (5, 1, 'ARCHIVED\n(Arxivlangan)', colors['session']),
]

for x, y, state, color in test_states:
    rect = FancyBboxPatch((x-1, y-0.4), 2, 0.8, boxstyle="round,pad=0.05", 
                          facecolor=color, edgecolor='black', linewidth=2)
    ax4.add_patch(rect)
    ax4.text(x, y, state, ha='center', va='center', fontsize=8, fontweight='bold', color='white')

# Test transitions
test_transitions = [
    ((5, 8.6), (2, 7.4), 'Start'),
    ((2, 6.6), (5, 7.4), 'Answer'),
    ((5, 6.6), (8, 6.4), 'Finish'),
    ((2, 6.6), (5, 6.4), '3 errors'),
    ((2, 6.6), (5, 4.4), '20 min'),
    ((5, 4.4), (8, 3.6), '18+ correct'),
    ((8, 4.4), (5, 1.4), 'Archive'),
    ((8, 3.6), (5, 1.4), 'Archive'),
    ((8, 6.4), (5, 1.4), 'Archive'),
]

for start, end, label in test_transitions:
    ax4.annotate('', xy=end, xytext=start, arrowprops=dict(arrowstyle='->', color=colors['arrow'], lw=1))

plt.tight_layout()
plt.savefig('AvtoTester_Diagrams.png', dpi=150, bbox_inches='tight', facecolor='white')
plt.close()

print("Diagrammalar yaratildi: AvtoTester_Diagrams.png")