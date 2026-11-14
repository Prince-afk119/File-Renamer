import os
import streamlit as st

st.set_page_config(page_title="File-Renamer",page_icon="📂",layout="wide")
st.title("File Renamer",help="this only renames files named getvid,getvid(1) etc")
st.header("Warning: This will rename all files in the folder",help="its undoable as long as the window hasnt been closed")


folder_path = st.text_input("Enter folder path",placeholder="C:\\users") 


keyword = st.text_input("Enter keyword to search for",placeholder="getvid")

Show_Name = st.text_input("Enter The Show/Anime Name",placeholder="Fire Force")

Season = st.number_input("Enter Season Number", step= 1)



if "rename_history" not in st.session_state:
    st.session_state.rename_history = []

def renamer():
    filenames = os.listdir(folder_path)
    for i in filenames:
        if keyword.lower() in i.lower() and Show_Name.lower() not in i.lower():
            if i[-7].isdigit() and i[-6].isdigit():
                episode = int(str(i[-7] + i[-6])) + 1
            elif i[-6].isdigit() and not i[-7].isdigit():
                episode = int(i[-6]) + 1
            else:
                episode = 1
            old_path = os.path.join(folder_path, i)
            new_path = os.path.join(folder_path, Show_Name +  " Season " + str(Season) + " Episode " + str(episode) + ".mp4")
            if not os.path.exists(new_path):
                st.session_state.rename_history.append((old_path, new_path))
                st.write(f"{i} -> {Show_Name} Season {Season} Episode {episode}")
                os.rename(old_path, new_path)
            else:
                st.write(f"Skipping {i}, destination already exists")
        else:
            st.write("The Keyword You Typed Was Not Found, But found " + i)

def undo():
    for old_path, new_path in st.session_state.rename_history:
        os.rename(new_path, old_path)
    st.session_state.rename_history = []

if folder_path and st.button("Rename"):
    renamer()

if st.button("Undo"):
    undo()
    
    
