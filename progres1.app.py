import numpy as np
import plotly.graph_objects as go

# Fungsi untuk menghitung fungsi gelombang tunggal
def phi(n, x, L):
    return np.sqrt(2 / L) * np.sin((n * np.pi * x) / L)

# Fungsi untuk menghitung fungsi gelombang antisimetri dua fermion
def psi(x1, x2, L):
    phi1x1 = phi(1, x1, L)
    phi2x2 = phi(2, x2, L)
    phi2x1 = phi(2, x1, L)
    phi1x2 = phi(1, x2, L)
    return (phi1x1 * phi2x2 - phi2x1 * phi1x2) / np.sqrt(2)

# Fungsi untuk menghasilkan plot
def generate_plots():
    L = 1.0
    N = 80
    x = np.linspace(0, L, N)
    
    # Hitung |Ψ(x1, x2)|^2
    X1, X2 = np.meshgrid(x, x)
    psi_vals = psi(X1, X2, L)
    z = psi_vals ** 2
    
    # Hitung densitas marginal ρ(x)
    dx = x[1] - x[0]
    rho = np.sum(z, axis=1) * dx  # Sum over x2 for each x1
    
    # Plot 3D Surface
    fig3d = go.Figure(data=[go.Surface(x=x, y=x, z=z, colorscale="Viridis", showscale=True,
                                       contours={"z": {"show": True, "usecolormap": True, "highlightcolor": "#ff0", "project": {"z": True}}})])
    fig3d.update_layout(
        title="|Ψ(x₁, x₂)|² (Fermion antisimetri)",
        scene=dict(
            xaxis_title="x₁",
            yaxis_title="x₂",
            zaxis_title="|Ψ|²",
            bgcolor="#0a0f1a"
        ),
        paper_bgcolor="#0a0f1a",
        font={"color": "#e2e8f0"}
    )
    fig3d.show()
    
    # Heatmap
    fig_heat = go.Figure(data=[go.Heatmap(z=z, x=x, y=x, colorscale="Viridis", colorbar={"title": "|Ψ|²"})])
    fig_heat.update_layout(
        title="Heatmap |Ψ(x₁, x₂)|²",
        xaxis_title="x₁",
        yaxis_title="x₂",
        paper_bgcolor="#0a0f1a",
        plot_bgcolor="#0a0f1a",
        font={"color": "#e2e8f0"}
    )
    fig_heat.show()
    
    # Marginal density
    fig_marg = go.Figure(data=[go.Scatter(x=x, y=rho, mode="lines", line={"color": "#3b82f6", "width": 3})])
    fig_marg.update_layout(
        title="Densitas Marginal ρ(x)",
        xaxis_title="x",
        yaxis_title="ρ(x)",
        paper_bgcolor="#0a0f1a",
        plot_bgcolor="#0a0f1a",
        font={"color": "#e2e8f0"}
    )
    fig_marg.show()

# Jalankan fungsi
if __name__ == "__main__":
    generate_plots()
