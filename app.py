import streamlit as st
import numpy as np
import math
import matplotlib.pyplot as plt
from scipy.interpolate import make_interp_spline
import random

# --- 1. 기본 설정 및 제목 ---
st.title("Generative Art: Blob Visualization")
st.write("Jupyter Notebook 코드를 변환하여 Streamlit에서 실행하는 예제입니다.")

# --- 2. Blob 생성 함수 (Notebook에서 가져옴) ---
def blob(center=(0.5, 0.5), r=0.3, points=200, wobble=0.15, smooth=True):
    angles = np.linspace(0, 2*math.pi, points, endpoint=False)
    # wobble_pattern 생성 로직
    wobble_pattern = wobble * (np.sin(3*angles) + 1) / 2
    radii = r * (1 + wobble_pattern * (np.random.rand(points) - 0.5))
    
    x = center[0] + radii * np.cos(angles)
    y = center[1] + radii * np.sin(angles)
    
    if smooth:
        angles_new = np.linspace(0, 2*math.pi, points*3)
        # k=3은 cubic spline
        if len(angles) > 3: # 보간을 위해 점이 충분한지 확인
            spline_x = make_interp_spline(angles, x, k=3)
            spline_y = make_interp_spline(angles, y, k=3)
            x = spline_x(angles_new)
            y = spline_y(angles_new)
    
    return x, y

# --- 3. 사이드바 UI (ipywidgets 대체) ---
st.sidebar.header("Parameters")

layers = st.sidebar.slider("Layers", min_value=3, max_value=20, value=8, step=1)
wobble = st.sidebar.slider("Wobble", min_value=0.01, max_value=2.0, value=0.15, step=0.01)
palette_mode = st.sidebar.selectbox("Palette Mode", ["pastel", "vivid", "mono", "random"])
seed = st.sidebar.slider("Seed", min_value=0, max_value=9999, value=0, step=1)

# --- 4. 그리기 로직 ---
# 시드 설정
np.random.seed(seed)
random.seed(seed)

# 색상 팔레트 정의 (Notebook 로직 추정 및 구현)
def get_color(mode):
    if mode == "pastel":
        return (random.uniform(0.6, 1.0), random.uniform(0.6, 1.0), random.uniform(0.6, 1.0))
    elif mode == "vivid":
        return (random.random(), random.random(), random.random())
    elif mode == "mono":
        val = random.random()
        return (val, val, val)
    else: # random
        return (random.random(), random.random(), random.random())

# 그림 그리기
fig, ax = plt.subplots(figsize=(6, 8))
ax.set_aspect('equal')
ax.axis('off')

# 레이어만큼 반복하여 Blob 그리기 (로직은 Notebook의 흐름을 따름)
for i in range(layers):
    # 중심 위치나 크기를 약간씩 변형하며 그리는 로직이 있을 것으로 추정되어 임의로 구성
    # 원본 코드의 정확한 루프 로직이 있다면 그 부분으로 대체하세요.
    center_x = 0.5 + (random.random() - 0.5) * 0.2
    center_y = 0.5 + (random.random() - 0.5) * 0.2
    radius = 0.3 + (random.random() - 0.5) * 0.1
    
    bx, by = blob(center=(center_x, center_y), r=radius, wobble=wobble)
    color = get_color(palette_mode)
    ax.fill(bx, by, color=color, alpha=0.7)

# --- 5. 결과 출력 ---
st.pyplot(fig)
