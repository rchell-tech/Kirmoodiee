import streamlit as st


st.set_page_config(
    page_title="Kirmoodie",
    page_icon=":material/graphic_eq:",
    layout="centered",
)

MOOD_OPTIONS = ["Happy", "Sad", "Energetic", "Relaxed"]

PLAYLISTS = {
    "Happy": {
        "message": "Nice to hear! Keep the good vibes going.",
        "icon": ":material/celebration:",
        "url": "https://open.spotify.com/playlist/7qnRet5c5wDQjictDj4Vj3",
    },
    "Sad": {
        "message": "Sorry you're feeling down. This playlist is here for you.",
        "icon": ":material/self_improvement:",
        "url": "https://open.spotify.com/playlist/5y8w5Ra7wNyYKdVxR9VZhs",
    },
    "Energetic": {
        "message": "That's awesome! Keep the energy moving.",
        "icon": ":material/bolt:",
        "url": "https://open.spotify.com/playlist/3g3R9nGUGgthVXaOjMFLTZ",
    },
    "Relaxed": {
        "message": "Perfect for slowing down and taking a breather.",
        "icon": ":material/spa:",
        "url": "https://open.spotify.com/playlist/2nBHm9NUQPW43a0wVypRyD",
    },
}


st.title("Kirmoodie")
st.caption("Mood-based playlists for every moment")

with st.container(border=True):
    st.subheader("How are you feeling?", divider=False)
    mood = st.segmented_control(
        "Choose your mood",
        options=MOOD_OPTIONS,
        default="Happy",
        selection_mode="single",
        label_visibility="collapsed",
        width="stretch",
    )

selected = mood or "Happy"
playlist = PLAYLISTS[selected]

with st.container(horizontal_alignment="center"):
    st.markdown(playlist["icon"])
    st.badge(selected, icon=playlist["icon"], color="violet")

st.space("small")

left, right = st.columns([1, 1], gap="medium")
with left:
    if st.button(
        "Generate playlist",
        icon=":material/queue_music:",
        type="primary",
        width="stretch",
    ):
        st.session_state.show_playlist = True

with right:
    if st.button(
        "Reset",
        icon=":material/restart_alt:",
        width="stretch",
    ):
        st.session_state.show_playlist = False
        st.rerun()

if st.session_state.get("show_playlist"):
    with st.container(border=True):
        st.markdown(f"### {playlist['icon']} Your {selected.lower()} playlist")
        st.write(playlist["message"])
        st.link_button(
            "Open in Spotify",
            playlist["url"],
            icon=":material/arrow_outward:",
            type="primary",
            width="stretch",
        )

st.space("medium")
st.caption("Made for better listening moments.")
st.caption("Created by [R] © 2026")
