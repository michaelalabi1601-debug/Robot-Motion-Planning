import streamlit as st 
import numpy as np 

# Page Configuration 
st.set_page_config(page_title="A* Path Planner",layout="wide")
st.title("Robot Path Finding Visualizer")

# Initialize Occupancy Grid (10x10)
if 'grid' not in st.session_state:
    st.session_state.grid = np.zeros((10,10))
    st.session_state.start_pos = (0,0)
    st.session_state.goal_pos = (9,9)

#Sidebar Controls
with st.sidebar:
    st.header("Configuration")
    mode=st.radio("Selection Mode",["Draw Walls","Set Start","Set Goal"])
    if st.button("Reset Grid"):
        st.session_state.grid = np.zeros((10,10))
        if "path" in st.session_state.path:
            del st.session_state.path
        st.rerun()

st.markdown("---")
if st.button("🤖 Find Path"):
    from planner import a_star_search
    path = a_star_search(
        st.session_state.grid,
        st.session_state.start_pos,
        st.session_state.goal_pos
    )
    if path:
        st.session_state.path = path
        st.success(f"Path Found! Length: {len(path)}steps")
    else:
        st.error("No Path Possible!")

#Interactive Grid Logic
for i in range(10):#Rows
    cols = st.columns(10) 
    for j in range(10): #Columns
        if (i, j) == st.session_state.start_pos:
            label = "🟩"
        elif (i, j) == st.session_state.goal_pos:
            label = "🟥"
        elif "path" in st.session_state and (i, j) in st.session_state.path:
            label = "🟦"
        elif st.session_state.grid[i, j] == 1:
            label = "⬛"
        else:
            label = "⬜"
            #The Button and the logic to update the grid based on the selected mode
       
        if cols[j].button(label, key=f"cell_{i}_{j}"):
            if mode == "Draw Walls":
                #Toggle: If it's a wall, make it empty; if it's empty make it a wall.
                st.session_state.grid[i, j] = 1 if st.session_state.grid[i, j] == 0 else 0 
            elif mode == "Set Start":          
                 st.session_state.start_pos = (i, j)
            elif mode == "Set Goal":
                st.session_state.goal_pos = (i, j)

            st.rerun()


