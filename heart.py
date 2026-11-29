import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

# Parametric heart curve
t = np.linspace(0, 2 * np.pi, 450)
target_x = 16 * np.sin(t) ** 3
target_y = (
    13 * np.cos(t)
    - 5 * np.cos(2 * t)
    - 2 * np.cos(3 * t)
    - np.cos(4 * t)
)

# Add slight organic scatter so particles form a glowing cosmic heart
rng = np.random.default_rng(42)
jitter_x = rng.normal(0, 0.45, size=len(t))
jitter_y = rng.normal(0, 0.45, size=len(t))
goal_x = target_x + jitter_x
goal_y = target_y + jitter_y

# Starting positions scattered out in deep space
start_angles = rng.uniform(0, 2 * np.pi, size=len(t))
start_radii = rng.uniform(28, 55, size=len(t))
start_x = start_radii * np.cos(start_angles)
start_y = start_radii * np.sin(start_angles)

# Background stars in space
star_x = rng.uniform(-35, 35, size=180)
star_y = rng.uniform(-35, 35, size=180)
star_sizes = rng.uniform(2, 18, size=180)

# Set up dark space figure
plt.style.use("dark_background")
fig, ax = plt.subplots(figsize=(7, 7))
fig.patch.set_facecolor("#050714")
ax.set_facecolor("#050714")

ax.set_xlim(-26, 26)
ax.set_ylim(-24, 24)
ax.set_aspect("equal")
ax.axis("off")

# Static background stars
ax.scatter(
    star_x,
    star_y,
    s=star_sizes,
    color="#dce6ff",
    alpha=0.55,
    edgecolors="none",
)

# Animated heart particles (outer glow + bright core)
glow_scatter = ax.scatter(
    start_x,
    start_y,
    s=55,
    color="#ff1e56",
    alpha=0.25,
    edgecolors="none",
)
core_scatter = ax.scatter(
    start_x,
    start_y,
    s=16,
    color="#ff7597",
    alpha=0.95,
    edgecolors="none",
)

# Message inside the heart (fades in as the heart comes together)
message_text = ax.text(
    0,
    1.2,
    "I Love Reneilwe\nwith all my heart",
    color="#ffffff",
    fontsize=20,
    fontweight="bold",
    ha="center",
    va="center",
    alpha=0.0,
    zorder=5,
)

total_frames = 135


def ease_out_cubic(p):
    return 1 - (1 - p) ** 3


def update(frame):
    raw_progress = min(frame / (total_frames * 0.75), 1.0)
    eased = ease_out_cubic(raw_progress)

    # Subtle gentle pulse once formed
    pulse = 1.0 + (0.025 * np.sin(frame * 0.18) if raw_progress >= 1.0 else 0.0)

    curr_x = (start_x + (goal_x - start_x) * eased) * pulse
    curr_y = (start_y + (goal_y - start_y) * eased) * pulse
    coords = np.column_stack((curr_x, curr_y))

    glow_scatter.set_offsets(coords)
    core_scatter.set_offsets(coords)

    # Fade text in during the second half of convergence
    text_alpha = np.clip((raw_progress - 0.45) / 0.55, 0.0, 1.0)
    message_text.set_alpha(float(text_alpha))

    return glow_scatter, core_scatter, message_text


ani = FuncAnimation(
    fig,
    update,
    frames=total_frames,
    interval=20,
    blit=True,
    repeat=False,
)

plt.tight_layout()
plt.show()