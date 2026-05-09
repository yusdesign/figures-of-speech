"""
app.py - Geometric Series: Figures of Speech
Illustrating geometric series through 2D, 3D, and fractal geometry
Requires: Python 3.14, streamlit>=1.28.0, plotly>=5.17.0, numpy>=1.24.0, scipy>=1.10.0
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np
from scipy.spatial import ConvexHull
import colorsys

# Page configuration
st.set_page_config(
    page_title="Geometric Series: Figures of Speech",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better presentation
st.markdown("""
<style>
    .figure-caption {
        font-size: 0.9rem;
        color: #555;
        text-align: center;
        margin-top: 0.5rem;
        font-style: italic;
    }
    .main-title {
        text-align: center;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        text-align: center;
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-title">Geometric Series: Figures of Speech</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Where algebra meets geometry — 2D, 3D, and fractal interpretations</p>', unsafe_allow_html=True)

# Sidebar controls
with st.sidebar:
    st.header("🎛️ Global Controls")
    ratio = st.slider("Common Ratio (r)", 0.1, 0.9, 0.5, 0.05)
    n_terms = st.slider("Number of Terms", 2, 20, 8)
    color_scheme = st.selectbox("Color Scheme", ["Viridis", "Plasma", "Turbo", "Rainbow"])
    
    st.divider()
    st.markdown("### 📐 The Mathematics")
    terms = [ratio**i for i in range(n_terms)]
    partial_sum = sum(terms)
    infinite_sum = 1 / (1 - ratio) if ratio < 1 else float('inf')
    
    st.latex(r"\sum_{n=0}^{\infty} r^n = \frac{1}{1-r}")
    st.write(f"**r = {ratio:.2f}**")
    st.write(f"Partial sum ({n_terms} terms): {partial_sum:.4f}")
    st.write(f"Infinite sum: {infinite_sum:.4f}")
    
    st.divider()
    st.markdown("*Each panel below shows a different geometric incarnation of the same mathematical truth.*")

# Helper functions
def get_colors(n, scheme='viridis'):
    """Generate n distinct colors from a colorscheme"""
    if scheme.lower() == 'viridis':
        return [f'rgb({int(r*255)},{int(g*255)},{int(b*255)})' 
                for r,g,b in [colorsys.hsv_to_rgb(i/n, 0.8, 0.9) for i in range(n)]]
    elif scheme.lower() == 'plasma':
        base = px.colors.sequential.Plasma
    elif scheme.lower() == 'turbo':
        base = px.colors.sequential.Turbo
    else:
        base = px.colors.sequential.Rainbow
    
    indices = np.linspace(0, len(base)-1, n).astype(int)
    return [base[i] for i in indices]

# ===== Create 2x3 grid of figures =====
col1, col2 = st.columns([1, 1])

# ============================================
# FIGURE 1: Infinite Staircase of Squares (2D)
# ============================================
with col1:
    st.subheader("1. The Endless Staircase of Squares")
    st.caption("Finite enclosure, infinite subdivision — a 2D proof that ∑(1/2)ⁿ = 2")
    
    fig1 = go.Figure()
    colors = get_colors(n_terms + 1, color_scheme)
    
    x_pos = 0
    y_pos = 0
    current_size = 1.0
    
    # Draw the bounding rectangle
    fig1.add_shape(type="rect", x0=0, y0=0, x1=2, y1=1,
                   line=dict(color="gray", width=2, dash="dash"),
                   fillcolor="rgba(200,200,200,0.1)")
    
    for i in range(n_terms):
        size = ratio**i
        if i == 0:
            # First square
            fig1.add_shape(type="rect", x0=x_pos, y0=y_pos, 
                          x1=x_pos+size, y1=y_pos+size,
                          line=dict(color="darkgray", width=1),
                          fillcolor=colors[i], opacity=0.7)
            x_pos += size
        else:
            # Alternate between horizontal and vertical placement
            if i % 2 == 0:  # Horizontal square
                fig1.add_shape(type="rect", x0=x_pos, y0=y_pos, 
                              x1=x_pos+size, y1=y_pos+size,
                              line=dict(color="darkgray", width=1),
                              fillcolor=colors[i], opacity=0.7)
                x_pos += size
            else:  # Vertical square
                fig1.add_shape(type="rect", x0=x_pos-size, y0=y_pos+size, 
                              x1=x_pos, y1=y_pos+2*size,
                              line=dict(color="darkgray", width=1),
                              fillcolor=colors[i], opacity=0.7)
                y_pos += size
    
    # Add annotations for sizes
    fig1.add_annotation(x=0.5, y=-0.1, text="1", showarrow=False, font=dict(size=10))
    fig1.add_annotation(x=1.25, y=-0.1, text=f"{ratio:.1f}", showarrow=False, font=dict(size=10))
    
    fig1.update_layout(
        showlegend=False,
        xaxis=dict(range=[-0.1, 2.2], showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(range=[-0.2, 1.2], showgrid=False, zeroline=False, showticklabels=False),
        height=350,
        margin=dict(l=10, r=10, t=30, b=10),
        plot_bgcolor='rgba(250,250,250,1)'
    )
    fig1.update_yaxes(scaleanchor="x", scaleratio=1)
    
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown(f'<p class="figure-caption">Each square is r={ratio:.2f} times the previous. The entire staircase fits in a 2×1 rectangle.</p>', unsafe_allow_html=True)

# ============================================
# FIGURE 2: Zeno's Arrow — Cumulative Convergence
# ============================================
with col2:
    st.subheader("2. Zeno's Arrow: Convergence Visualized")
    st.caption("Each step covers a fraction of the remaining distance — the limit is reached in finite 'time'")
    
    fig2 = go.Figure()
    positions = np.cumsum([ratio**i for i in range(n_terms)])
    
    # Draw the target line
    fig2.add_hline(y=infinite_sum, line_dash="dash", line_color="green", 
                   annotation_text=f"Limit: {infinite_sum:.3f}")
    
    # Points at each step
    for i in range(n_terms):
        fig2.add_trace(go.Scatter(
            x=[i], y=[positions[i]],
            mode='markers+text',
            marker=dict(size=12, color=colors[i], symbol='circle'),
            text=[f"{positions[i]:.3f}"],
            textposition="top center",
            showlegend=False,
            hoverinfo='text',
            hovertext=f"Step {i+1}: Position = {positions[i]:.4f}"
        ))
    
    # Connect with steps
    fig2.add_trace(go.Scatter(
        x=list(range(n_terms)),
        y=positions,
        mode='lines+markers',
        line=dict(color='steelblue', width=1.5),
        marker=dict(size=6),
        showlegend=False
    ))
    
    # Add "remaining distance" arrows
    for i in range(n_terms - 1):
        fig2.add_annotation(
            x=i + 0.5, y=positions[i],
            ax=i + 0.5, ay=positions[i+1],
            xref="x", yref="y",
            axref="x", ayref="y",
            text="",
            showarrow=True,
            arrowhead=2,
            arrowsize=1,
            arrowwidth=1,
            arrowcolor='red'
        )
    
    fig2.update_layout(
        xaxis_title="Step Number",
        yaxis_title="Cumulative Sum",
        height=350,
        margin=dict(l=10, r=10, t=30, b=10),
        hovermode='closest'
    )
    
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown(f'<p class="figure-caption">After {n_terms} steps, we reach {positions[-1]:.4f}. The infinite sum is {infinite_sum:.4f}.</p>', unsafe_allow_html=True)

# ============================================
# FIGURE 3: Sierpinski Triangle — Fractal Geometry
# ============================================
st.divider()
col3, col4 = st.columns([1, 1])

with col3:
    st.subheader("3. Sierpinski's Triangle: Finite Area, Infinite Perimeter")
    st.caption("Each iteration removes a geometric series of triangles — area → 0, perimeter → ∞")
    
    def generate_sierpinski(depth, scale=1.0):
        """Generate triangles for Sierpinski fractal at given depth"""
        triangles = []
        
        def sierpinski(x, y, size, d):
            if d == 0:
                triangles.append({
                    'x': [x, x + size/2, x + size],
                    'y': [y, y + size * np.sqrt(3)/2, y]
                })
            else:
                half = size / 2
                h = size * np.sqrt(3) / 4
                # Bottom left
                sierpinski(x, y, half, d-1)
                # Bottom right
                sierpinski(x + half, y, half, d-1)
                # Top
                sierpinski(x + half/2, y + h, half, d-1)
        
        sierpinski(0, 0, scale, depth)
        return triangles
    
    sierpinski_depth = st.slider("Fractal Depth", 0, 5, 3, key="sierpinski_depth")
    
    fig3 = go.Figure()
    triangles = generate_sierpinski(sierpinski_depth, 100)
    
    colors_sierp = get_colors(len(triangles), color_scheme)
    
    for i, tri in enumerate(triangles):
        fig3.add_trace(go.Scatter(
            x=tri['x'] + [tri['x'][0]],  # Close the triangle
            y=tri['y'] + [tri['y'][0]],
            fill='toself',
            fillcolor=colors_sierp[i % len(colors_sierp)],
            line=dict(color='black', width=0.5),
            showlegend=False,
            hoverinfo='skip'
        ))
    
    # Calculate area and perimeter
    initial_area = 0.5 * 100 * 100 * np.sqrt(3)/2
    removed_area = sum([(3**(i)) * (initial_area / (4**(i+1))) for i in range(sierpinski_depth)])
    remaining_area = initial_area - removed_area
    
    fig3.update_layout(
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-5, 105]),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-5, 95]),
        height=400,
        margin=dict(l=10, r=10, t=30, b=10),
        plot_bgcolor='rgba(250,250,250,1)'
    )
    fig3.update_yaxes(scaleanchor="x", scaleratio=1)
    
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown(f'''
    <p class="figure-caption">
    Depth {sierpinski_depth}: Removed area = ∑₀<sup>d</sup> 3ⁿ/(4ⁿ⁺¹) = {removed_area/initial_area:.1%} of original<br>
    Remaining: {remaining_area:.1f} / {initial_area:.1f} units² — heading to zero
    </p>
    ''', unsafe_allow_html=True)

# ============================================
# FIGURE 4: 3D Tower of Cubes — Gabriel's Wedding Cake
# ============================================
with col4:
    st.subheader("4. Gabriel's Wedding Cake (3D)")
    st.caption("Finite volume, infinite surface area — a 3D geometric series")
    
    fig4 = go.Figure()
    
    # Create stacked cubes
    x_center, y_center = 0, 0
    current_size = 1.0
    z_pos = 0
    
    for i in range(min(n_terms, 8)):  # Limit for visual clarity
        size = ratio**i
        half = size / 2
        
        # Define cube vertices
        x = [x_center - half, x_center + half, x_center + half, x_center - half, x_center - half]
        y = [y_center - half, y_center - half, y_center + half, y_center + half, y_center - half]
        
        # Bottom face
        fig4.add_trace(go.Scatter3d(
            x=x, y=y, z=[z_pos]*5,
            mode='lines',
            line=dict(color='black', width=1),
            showlegend=False
        ))
        # Top face
        fig4.add_trace(go.Scatter3d(
            x=x, y=y, z=[z_pos + size]*5,
            mode='lines',
            line=dict(color='black', width=1),
            showlegend=False
        ))
        # Vertical edges
        for j in range(4):
            fig4.add_trace(go.Scatter3d(
                x=[x[j], x[j]], y=[y[j], y[j]], 
                z=[z_pos, z_pos + size],
                mode='lines',
                line=dict(color='black', width=1),
                showlegend=False
            ))
        
        # Fill faces with semi-transparent color
        # Bottom
        fig4.add_mesh3d(
            x=[x_center - half, x_center + half, x_center + half, x_center - half],
            y=[y_center - half, y_center - half, y_center + half, y_center + half],
            z=[z_pos, z_pos, z_pos, z_pos],
            color=colors[i],
            opacity=0.4,
            showscale=False
        )
        # Top
        fig4.add_mesh3d(
            x=[x_center - half, x_center + half, x_center + half, x_center - half],
            y=[y_center - half, y_center - half, y_center + half, y_center + half],
            z=[z_pos + size, z_pos + size, z_pos + size, z_pos + size],
            color=colors[i],
            opacity=0.4,
            showscale=False
        )
        
        z_pos += size
    
    # Calculate volumes
    total_volume = sum([(ratio**i)**3 for i in range(min(n_terms, 8))])
    infinite_volume = 1 / (1 - ratio**3) if ratio**3 < 1 else float('inf')
    
    fig4.update_layout(
        scene=dict(
            xaxis=dict(showgrid=False, showticklabels=False, title=''),
            yaxis=dict(showgrid=False, showticklabels=False, title=''),
            zaxis=dict(showgrid=False, showticklabels=False, title=''),
            camera=dict(eye=dict(x=1.5, y=1.5, z=1.2)),
            aspectmode='data'
        ),
        height=450,
        margin=dict(l=10, r=10, t=30, b=10),
    )
    
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown(f'<p class="figure-caption">Volume = ∑(r³)ⁿ = {total_volume:.3f} (→ {infinite_volume:.3f}). The cake is finite, but its surface grows endlessly.</p>', unsafe_allow_html=True)

# ============================================
# FIGURE 5: Golden Rectangle Spiral
# ============================================
st.divider()
col5, col6 = st.columns([1, 1])

with col5:
    st.subheader("5. Golden Rectangle: A Spiral of Squares")
    st.caption("Each square's area forms a geometric sequence — self-similarity personified")
    
    phi = (1 + np.sqrt(5)) / 2
    
    fig5 = go.Figure()
    
    # Generate golden spiral squares
    x, y = 0, 0
    width, height = 1.0, 1.0 / phi
    direction = 0  # 0=right, 1=up, 2=left, 3=down
    
    golden_colors = get_colors(min(n_terms, 15), 'plasma')
    
    for i in range(min(n_terms, 12)):
        if direction == 0:  # Right
            fig5.add_shape(type="rect", x0=x, y0=y, x1=x+width, y1=y+height,
                          line=dict(color="goldenrod", width=1.5),
                          fillcolor=golden_colors[i], opacity=0.6)
            x += width
        elif direction == 1:  # Up
            fig5.add_shape(type="rect", x0=x-width, y0=y, x1=x, y1=y+height,
                          line=dict(color="goldenrod", width=1.5),
                          fillcolor=golden_colors[i], opacity=0.6)
            y += height
        elif direction == 2:  # Left
            fig5.add_shape(type="rect", x0=x-width, y0=y-height, x1=x, y1=y,
                          line=dict(color="goldenrod", width=1.5),
                          fillcolor=golden_colors[i], opacity=0.6)
            x -= width
        else:  # Down
            fig5.add_shape(type="rect", x0=x, y0=y-height, x1=x+width, y1=y,
                          line=dict(color="goldenrod", width=1.5),
                          fillcolor=golden_colors[i], opacity=0.6)
            y -= height
        
        # Rotate: swap dimensions and scale
        width, height = height, width / phi
        direction = (direction + 1) % 4
    
    # Add spiral curve
    theta = np.linspace(0, 4*np.pi, 200)
    a, b = 0.2, phi
    r = a * np.exp(b * theta / (2*np.pi))
    x_spiral = 0.5 + r * np.cos(theta) * 0.3
    y_spiral = 0.5 + r * np.sin(theta) * 0.3
    
    fig5.add_trace(go.Scatter(
        x=x_spiral, y=y_spiral,
        mode='lines',
        line=dict(color='gold', width=2),
        showlegend=False
    ))
    
    fig5.update_layout(
        xaxis=dict(range=[-0.5, 2], showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(range=[-0.5, 1.5], showgrid=False, zeroline=False, showticklabels=False),
        height=400,
        margin=dict(l=10, r=10, t=30, b=10),
        plot_bgcolor='rgba(250,250,250,1)'
    )
    fig5.update_yaxes(scaleanchor="x", scaleratio=1)
    
    st.plotly_chart(fig5, use_container_width=True)
    st.markdown(f'<p class="figure-caption">Golden ratio φ = {phi:.4f}. Square areas decrease by 1/φ² ≈ {1/phi**2:.4f} each step — a geometric series in space.</p>', unsafe_allow_html=True)

# ============================================
# FIGURE 6: Matryoshka Recursion — Nested Similarity
# ============================================
with col6:
    st.subheader("6. Matryoshka Recursion: Nested Self-Similarity")
    st.caption("Each doll contains a smaller version of itself — geometric series in volume and scale")
    
    fig6 = go.Figure()
    
    # Draw nested circles (dolls)
    center_x, center_y = 0, 0
    base_radius = 1.0
    
    for i in range(min(n_terms, 10)):
        radius = base_radius * (ratio**i)
        
        # Draw doll body
        theta = np.linspace(0, 2*np.pi, 50)
        x_circle = center_x + radius * np.cos(theta)
        y_circle = center_y + radius * np.sin(theta)
        
        fig6.add_trace(go.Scatter(
            x=x_circle, y=y_circle,
            mode='lines',
            fill='toself',
            fillcolor=colors[i],
            line=dict(color='black', width=1),
            opacity=0.5,
            showlegend=False,
            hoverinfo='text',
            hovertext=f"Doll {i+1}: radius={radius:.3f}, volume∝{radius**3:.3f}"
        ))
        
        # Draw "face" on the top half
        face_y = center_y + radius * 0.3
        face_radius = radius * 0.2
        face_theta = np.linspace(0, 2*np.pi, 20)
        face_x = center_x + face_radius * np.cos(face_theta)
        face_y_arr = face_y + face_radius * np.sin(face_theta)
        
        fig6.add_trace(go.Scatter(
            x=face_x, y=face_y_arr,
            mode='lines',
            fill='toself',
            fillcolor='white',
            line=dict(color='black', width=1),
            showlegend=False,
            hoverinfo='skip'
        ))
        
        # Scale factor annotation for first few
        if i < 3:
            fig6.add_annotation(
                x=center_x + radius + 0.05, y=center_y,
                text=f"r<sup>{i}</sup>",
                showarrow=False,
                font=dict(size=9)
            )
    
    fig6.update_layout(
        xaxis=dict(range=[-1.5, 1.5], showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(range=[-1.5, 1.5], showgrid=False, zeroline=False, showticklabels=False),
        height=400,
        margin=dict(l=10, r=10, t=30, b=10),
        plot_bgcolor='rgba(250,250,250,1)'
    )
    fig6.update_yaxes(scaleanchor="x", scaleratio=1)
    
    st.plotly_chart(fig6, use_container_width=True)
    st.markdown(f'<p class="figure-caption">Each doll\'s volume is r³ = {(ratio**3):.4f} of the previous. Total volume of infinite dolls = 1/(1-r³) = {infinite_volume:.4f}.</p>', unsafe_allow_html=True)

# ============================================
# FIGURE 7: The Infinite Echo — Barbershop Mirrors
# ============================================
st.divider()
col7, col8 = st.columns([1, 1])

with col7:
    st.subheader("7. The Barber's Mirror: Infinite Regress")
    st.caption("Two parallel mirrors create an infinite sequence of reflections — each fainter by factor r")
    
    fig7 = go.Figure()
    
    # Draw two parallel mirrors
    fig7.add_shape(type="line", x0=-3, y0=-1, x1=3, y1=-1,
                   line=dict(color="silver", width=8))
    fig7.add_shape(type="line", x0=-3, y0=1, x1=3, y1=1,
                   line=dict(color="silver", width=8))
    
    # Original candle
    fig7.add_trace(go.Scatter(
        x=[0], y=[0],
        mode='markers+text',
        marker=dict(size=20, symbol='star', color='gold'),
        text=['🕯️'],
        textposition='middle center',
        textfont=dict(size=20),
        showlegend=False,
        hoverinfo='text',
        hovertext="Original candle: brightness = 1"
    ))
    
    # Reflection sequence
    for i in range(1, min(n_terms, 10)):
        brightness = ratio**i
        opacity = max(0.1, brightness)
        
        # Upward reflections
        y_up = 2*i
        fig7.add_trace(go.Scatter(
            x=[0], y=[y_up],
            mode='markers+text',
            marker=dict(size=20 * np.sqrt(brightness), symbol='star', 
                       color='gold', opacity=opacity),
            text=['🕯️'],
            textposition='middle center',
            textfont=dict(size=20 * np.sqrt(brightness)),
            showlegend=False,
            hoverinfo='text',
            hovertext=f"Reflection {i}: brightness = r^{i} = {brightness:.4f}"
        ))
        
        # Downward reflections
        y_down = -2*i
        fig7.add_trace(go.Scatter(
            x=[0], y=[y_down],
            mode='markers+text',
            marker=dict(size=20 * np.sqrt(brightness), symbol='star',
                       color='gold', opacity=opacity),
            text=['🕯️'],
            textposition='middle center',
            textfont=dict(size=20 * np.sqrt(brightness)),
            showlegend=False,
            hoverinfo='text',
            hovertext=f"Reflection {i}: brightness = r^{i} = {brightness:.4f}"
        ))
    
    total_brightness = sum([ratio**i for i in range(min(n_terms, 10))])
    infinite_brightness = 1 / (1 - ratio)
    
    fig7.update_layout(
        xaxis=dict(range=[-1, 1], showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(range=[-20, 20], showgrid=False, zeroline=False, showticklabels=False),
        height=400,
        margin=dict(l=10, r=10, t=30, b=10),
        plot_bgcolor='rgba(20,20,30,1)'  # Dark background for mirror effect
    )
    
    st.plotly_chart(fig7, use_container_width=True)
    st.markdown(f'<p class="figure-caption">Total visible brightness = ∑rⁿ = {total_brightness:.3f} (→ {infinite_brightness:.3f}). Each echo is a geometric term.</p>', unsafe_allow_html=True)

# ============================================
# FIGURE 8: 3D Geometric Series Surface
# ============================================
with col8:
    st.subheader("8. The Surface of Convergence (3D)")
    st.caption("A parametric surface whose height encodes geometric series convergence")
    
    # Create a surface that shows convergence behavior
    x = np.linspace(-1, 1, 50)
    y = np.linspace(-1, 1, 50)
    X, Y = np.meshgrid(x, y)
    
    # Geometric series-inspired surface
    R = np.sqrt(X**2 + Y**2)
    Z = 1 / (1 - R + 0.01)  # Slight offset to avoid singularity
    Z = np.clip(Z, 0, 10)
    
    fig8 = go.Figure(data=[go.Surface(
        z=Z, x=X, y=Y,
        colorscale='Viridis',
        showscale=True,
        colorbar=dict(title="Sum Value"),
        hovertemplate='x: %{x:.2f}<br>y: %{y:.2f}<br>sum: %{z:.2f}<extra></extra>'
    )])
    
    # Add the critical circle |r| = 1
    theta = np.linspace(0, 2*np.pi, 100)
    circle_x = np.cos(theta)
    circle_y = np.sin(theta)
    circle_z = np.ones_like(theta) * 10
    
    fig8.add_trace(go.Scatter3d(
        x=circle_x, y=circle_y, z=circle_z,
        mode='lines',
        line=dict(color='red', width=3),
        name='|r| = 1 (divergence boundary)'
    ))
    
    fig8.update_layout(
        scene=dict(
            xaxis_title='Re(r)',
            yaxis_title='Im(r)',
            zaxis_title='∑ rⁿ',
            camera=dict(eye=dict(x=1.8, y=1.8, z=1.2)),
        ),
        height=450,
        margin=dict(l=10, r=10, t=30, b=10),
        showlegend=True
    )
    
    st.plotly_chart(fig8, use_container_width=True)
    st.markdown(f'<p class="figure-caption">The surface z = 1/(1-|r|) shows how the infinite sum blows up as |r| → 1. The red circle marks the boundary of convergence.</p>', unsafe_allow_html=True)

# ============================================
# FINAL SUMMARY
# ============================================
st.divider()
st.markdown("""
### 🎯 The Geometry in "Geometric" Series

What unites all these figures is **self-similarity** — the mathematical poetry of parts echoing the whole:

| **Figure** | **Geometric Insight** | **Series Formula** |
|------------|----------------------|-------------------|
| Staircase of Squares | Finite area, infinite perimeter | ∑ rⁿ = 1/(1-r) |
| Zeno's Arrow | Infinite steps, finite distance | Same |
| Sierpinski Triangle | Zero area, infinite boundary | Area = 1 - ∑ 3ⁿ⁻¹/4ⁿ |
| Gabriel's Cake | Finite volume, infinite surface | ∑ (r³)ⁿ |
| Golden Spiral | Self-similarity in architecture | ∑ (1/φ²)ⁿ |
| Matryoshka Dolls | Nested volumes | ∑ (r³)ⁿ |
| Barber's Mirror | Infinite brightness echoes | ∑ rⁿ |

**The figure of speech is this**: *An infinite progression of ever-smaller selves, contained within a finite whole — that is the geometric series made visible.*
""")

# Footer
st.divider()
st.markdown(
    "<p style='text-align: center; color: #999; font-size: 0.8rem;'>"
    "Created with Python 3.14 • Streamlit • Plotly • NumPy • SciPy | "
    "Geometric Series: Where Numbers Take Shape"
    "</p>",
    unsafe_allow_html=True
)
