import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
#mean-square-error
def mse(y_actual, y_pred):
    return np.mean((y_actual - y_pred) ** 2)

X = np.linspace(0, 10, 100)


slope = 2.5
noise = np.random.normal(0, 2, 100)
y = slope * X + noise

m = st.slider("Slope (m)", -5.0, 5.0, 1.0)
b = st.slider("Intercept (b)", -10.0, 10.0, 0.0)

st.write(f"### Current Line: y = {m:.2f}x + {b:.2f}")
y_pred = m * X + b
error = mse(y, y_pred)
# Create grid of m and b values
m_vals = np.linspace(-5, 5, 50)
b_vals = np.linspace(-10, 10, 50)

M, B = np.meshgrid(m_vals, b_vals)

# Compute MSE for each (m, b)
Z = np.zeros_like(M)

for i in range(len(b_vals)):
    for j in range(len(m_vals)):
        y_temp = M[i, j] * X + B[i, j]
        Z[i, j] = mse(y, y_temp)
residuals = y - y_pred
st.metric(label="Mean Squared Error", value=f"{error:.2f}")
fig, ax = plt.subplots()
ax.scatter(X, y, label="Data")
ax.plot(X, y_pred, linestyle='--', label="Your Line")
for i in range(len(X)):
    if residuals[i] > 0:
        color = "red"  
    else:
        color = "green" 
    
    ax.plot([X[i], X[i]], [y[i], y_pred[i]], color=color, alpha=0.6)
ax.set_xlabel("X")
ax.set_ylabel("y")
ax.set_title("Scatter Plot with Noise")
ax.legend()



st.pyplot(fig)
st.subheader("Loss Surface (MSE)")

fig_contour = go.Figure()

# Contour heatmap
fig_contour.add_trace(go.Contour(
    x=m_vals,
    y=b_vals,
    z=Z,
    colorscale="Viridis",
    contours=dict(showlabels=True)
))

# Mark current (m, b)
fig_contour.add_trace(go.Scatter(
    x=[m],
    y=[b],
    mode="markers",
    marker=dict(color="red", size=10),
    name="Your Position"
))

fig_contour.update_layout(
    xaxis_title="Slope (m)",
    yaxis_title="Intercept (b)",
    title="MSE Loss Landscape"
)

st.plotly_chart(fig_contour)