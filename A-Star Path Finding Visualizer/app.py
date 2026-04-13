import streamlit as st 
import numpy as np 
import plotly.express as px

# Page Configuration 
st.set_page_config(page_title="A* Path Planner",layout="wide")
st.title("Robot Path Finding Visualizaer")

# Initialize Occupancy Grid (10x10)
if 'grid' not in st.session_state:
    st.session_state.grid = np.zeros((10,10))
    st.session_state.start_pos = (0,0)
    st.session_state.goal_pos = (9,9)
    # Set intitial start/goal positions on the grid 
    st.session_state.grid[st.session_state.start_pos] = 2
    st.session_state.grid[st.session_state.goal_pos] = 3

#Sidebar Controls
with st.sidebar:
    st.header("Configuration")
    mode=st.radio("Selection Mode",["Draw Walls","Set Start","Set Goal"])
    if st.button("Reset Grid"):
        st.session_state.grid = np.zeros((10,10))
        st.rerun()

#Visualation Logic - Using a Plotly Heatmap 
fig=px.imshow(
    st.session_state.grid,
    color_continuous_scale=[
        (0,"white"),    # 0 : Empty
        (0.33,"black"), # 1 : Wall
        (0.66,"green"), # 2 : start
        (1,"red")       # 3 : goal
    ],
    zmin=0, zmax=3
)   

#Hide the color bar and clean up axes
fig.update_coloraxes(showscale=False)
fig.update_layout(width=600,height=600,margin=dict(l=20,r=20,t=20,b=20))

#Display Map 
st.plotly_chart(fig, use_container_width=True)