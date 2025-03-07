import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置字体为 SimHei
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
st.set_page_config(page_title="三元一次方程几何意义可视化")
st.title("📐 三元一次方程几何意义可视化")
st.markdown("""
本应用用于可视化三元一次方程 **ax + by + cz + d = 0** 的几何意义。
在三维空间中，该方程表示一个平面。调整下方参数观察平面变化：
""")

# 创建参数输入列
col1, col2, col3, col4 = st.columns(4)
with col1:
    a = st.number_input("参数 a", value=2.0)
with col2:
    b = st.number_input("参数 b", value=3.0)
with col3:
    c = st.number_input("参数 c", value=4.0)
with col4:
    d = st.number_input("参数 d", value=-5.0)

try:
    if c == 0:
        raise ValueError("参数c不能为零")

    # 生成网格数据
    x = np.linspace(-10, 10, 50)
    y = np.linspace(-10, 10, 50)
    X, Y = np.meshgrid(x, y)
    Z = (-a * X - b * Y - d) / c

    # 创建3D图形
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    # 绘制平面
    surface = ax.plot_surface(X, Y, Z,
                              cmap='viridis',
                              alpha=0.8,
                              rstride=1,
                              cstride=1)

    # 设置坐标轴标签
    ax.set_xlabel('X轴', labelpad=15)
    ax.set_ylabel('Y轴', labelpad=15)
    ax.set_zlabel('Z轴', labelpad=15)

    # 添加颜色条
    fig.colorbar(surface, shrink=0.5, aspect=5)

    # 设置视角
    ax.view_init(elev=25, azim=45)

    # 显示图形
    st.pyplot(fig)

except ValueError as e:
    st.error(f"输入错误：{e}")
except ZeroDivisionError:
    st.error("发生除零错误，请检查参数组合")
except Exception as e:
    st.error(f"发生未知错误：{str(e)}")

st.markdown("""
### 使用说明
1. 通过上方滑动条调整方程参数
2. 观察3D平面随参数变化的规律
3. 支持鼠标交互操作：
   - 左键拖动旋转视角
   - 右键拖动缩放视图
   - 滚轮调整缩放等级
""")