import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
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