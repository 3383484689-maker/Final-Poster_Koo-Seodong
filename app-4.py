
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import random
from matplotlib.colors import LinearSegmentedColormap

# ========== Sakura Palette ==========
def load_sakura_palette():
    return [
        (1.0, 0.86, 0.90),   # light pink
        (0.98, 0.73, 0.82),  # sakura pink
        (1.0, 0.95, 0.97),   # pale blossom
        (0.93, 0.53, 0.68),  # vivid blossom pink
        (0.90, 0.45, 0.60),  # rose pink
        (0.87, 0.38, 0.55),  # magenta pink
        (0.85, 0.30, 0.50),  # cerise pink
        (0.90, 0.82, 0.88),  # misty lilac
        (0.86, 0.76, 0.93)   # lavender
    ]

# ========== Flower Shape ==========
def flower(center=(0.5, 0.5), r=0.3, petals=5, wobble=0.05):
    t = np.linspace(0, 2 * np.pi, 300)
    base_r = r * (1 + wobble * np.cos(petals * t))
    x = center[0] + base_r * np.cos(t)
    y = center[1] + base_r * np.sin(t)
    return x, y

# ========== Sakura Poster ==========
def generate_sakura_poster(num_flowers=12, petal_wobble=0.05, seed=None):
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)

    fig, ax = plt.subplots(figsize=(8, 10))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    # Gradient background
    cmap = LinearSegmentedColormap.from_list("sakura_bg", ["#fff9fb", "#ffe3ec", "#e7d5f0"])
    ax.imshow(np.linspace(0, 1, 300).reshape(1, -1),
              cmap=cmap, aspect='auto', extent=[0, 1, 0, 1], alpha=1.0)

    palette = load_sakura_palette()

    for _ in range(num_flowers):
        x_center = random.uniform(-0.3, 1.5)
        y_center = random.uniform(0, 1.2)
        r = random.uniform(0.15, 0.25)
        color = random.choice(palette)
        petals = random.randint(4, 8)

        x, y = flower(center=(x_center + 0.2 * y_center, 1 - y_center),
                      r=r, petals=petals, wobble=petal_wobble)

        shadow_color = tuple(c * 0.5 for c in color)
        ax.fill(x + 0.01, y - 0.01, color=shadow_color, alpha=0.2)
        ax.fill(x, y, color=color, alpha=0.8, linewidth=0)

    # Falling petals
    for _ in range(80):
        px, py = random.random(), random.random()
        size = random.uniform(0.002, 0.008)
        petal_color = random.choice(palette)
        circle = plt.Circle((px, py), size, color=petal_color, alpha=random.uniform(0.3, 0.7))
        ax.add_patch(circle)

    # Title Text
    ax.text(0.5, 0.15, "Sakura", ha='center', va='center',
            fontsize=44, color='#d86b93', fontfamily='serif',
            fontweight='bold', alpha=0.85)
    ax.text(0.5, 0.10, "breeze and blossom", ha='center', va='center',
            fontsize=18, color='#b77c9e', fontfamily='serif', alpha=0.8)

    st.pyplot(fig)

# ========== Streamlit UI ==========
st.set_page_config(page_title="Sakura Final Poster", page_icon="🌸", layout="centered")
st.title("🌸 Sakura Final Poster Generator")
st.markdown("Create a web-based generative art poster inspired by **Sakura petals** 🌸")

num_flowers = st.sidebar.slider("Number of Flowers", 5, 30, 12)
wobble = st.sidebar.slider("Petal Wobble", 0.0, 0.2, 0.05, 0.01)
seed = st.sidebar.number_input("Seed", min_value=0, max_value=9999, value=42)
generate = st.sidebar.button("Generate Poster")

if generate:
    generate_sakura_poster(num_flowers=num_flowers, petal_wobble=wobble, seed=seed)
else:
    st.info("👈 Adjust settings and click 'Generate Poster' to view your Sakura art.")
