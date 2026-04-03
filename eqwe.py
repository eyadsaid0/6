import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import streamlit as st


def compute_d_spacing(crystal_type, a, c, h, k, l):
    if h == 0 and k == 0 and l == 0:
        raise ValueError("Invalid Miller indices")

    if crystal_type in {"cubic", "bcc", "fcc"}:
        return a / math.sqrt(h**2 + k**2 + l**2)

    if crystal_type == "tetragonal":
        return 1 / math.sqrt((h**2 + k**2)/a**2 + (l**2)/c**2)

    if crystal_type == "hexagonal":
        return 1 / math.sqrt((4/3)*(h**2 + h*k + k**2)/a**2 + (l**2)/c**2)


def compute_theta(lam, d):
    val = lam / (2*d)
    if val > 1:
        return None
    return math.degrees(math.asin(val))


def plot_diagram(theta_deg, d, progress=1.0):
    theta = math.radians(theta_deg)
    L = 3 * progress

    fig, ax = plt.subplots(figsize=(8,4))

    # planes
    ax.plot([-4,4],[0,0],'k',lw=2)
    ax.plot([-4,4],[-1,-1],'gray',lw=1.5)

    # normal
    ax.plot([0,0],[-1.5,2],'--',color='gray')

    # rays (animated)
    ax.arrow(-L*math.cos(theta), L*math.sin(theta),
             L*math.cos(theta), -L*math.sin(theta),
             head_width=0.1, color='blue')

    ax.arrow(0,0,
             L*math.cos(theta), L*math.sin(theta),
             head_width=0.1, color='red')

    # angle
    ax.add_patch(Arc((0,0),1.5,1.5,theta1=0,theta2=theta_deg,color='red'))

    # d spacing
    ax.annotate("", xy=(3,0), xytext=(3,-1),
                arrowprops=dict(arrowstyle="<->"))
    ax.text(3.2,-0.5,f"d={d:.3f}")

    ax.set_xlim(-4,4)
    ax.set_ylim(-1.5,2)
    ax.axis("off")

    return fig


def main():
    st.title("🔥 XRD Interactive Simulator")

    # inputs
    lam = st.sidebar.slider("Wavelength λ",0.5,2.0,1.54)
    a = st.sidebar.slider("Unit Cell a",1.0,6.0,4.0)

    crystal = st.sidebar.selectbox(
        "Crystal Type",
        ["cubic","bcc","fcc","tetragonal","hexagonal"]
    )

    c = a
    if crystal in ["tetragonal","hexagonal"]:
        c = st.sidebar.slider("c",1.0,6.0,5.0)

    h = st.sidebar.number_input("h",1)
    k = st.sidebar.number_input("k",1)
    l = st.sidebar.number_input("l",1)

    d = compute_d_spacing(crystal,a,c,h,k,l)
    theta = compute_theta(lam,d)

    st.write(f"### d-spacing = {d:.4f}")
    
    if theta:
        st.write(f"### θ = {theta:.2f}°")

        # animation slider
        progress = st.slider("Animation",0.0,1.0,1.0)

        fig = plot_diagram(theta,d,progress)
        st.pyplot(fig)

    else:
        st.error("No solution (λ > 2d)")


if __name__ == "__main__":
    main()