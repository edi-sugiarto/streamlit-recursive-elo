import streamlit as st
from server.utils import set_page_config_default, apply_custom_css

# Set the page configuration
set_page_config_default()
st.set_page_config(
    page_title="Acknowledgements",
    page_icon=":tada:",
    layout="wide",
    initial_sidebar_state="auto",
)

# Custom CSS for the updated theme
apply_custom_css()

# Title of the app
st.markdown('<h2 class="sub-header">Acknowledgements</h2>', unsafe_allow_html=True)


# Create two columns for the main content and inspiration
col1, col2 = st.columns([3, 1])

# Introduction text in the first column
with col1:
    st.markdown("""
    <div class='section'>
    Thank you for using our application. We appreciate your visit and would like to acknowledge the following individuals and organizations for their contributions and support.
    </div>
    """, unsafe_allow_html=True)

    # Combined Acknowledgements for Individuals and Organizations
    st.markdown('<h3 class="sub-header">Individuals and Organizations</h3>', unsafe_allow_html=True)
    st.markdown("""
    <div class='section'>
    - Mentors: Mas Kurnia Anwar Ra'if and others for their invaluable guidance and direction.<br>
    - Junyi Academy: Providers of the massive open-source student activity data.
    - Inspiration: Nicholas Hilton for his extensive studies of Elo Rating on football.
    - Dibimbing.id: For providing the platform and resources necessary for our growth and success.
    </div>
    """, unsafe_allow_html=True)

    # Special Thanks
    st.markdown('<h3 class="sub-header">Special Thanks</h3>', unsafe_allow_html=True)
    st.markdown("""
    <div class='section'>
    A special thanks to our families and friends for their continuous encouragement and support.
    </div>
    """, unsafe_allow_html=True)

    # Developers Involved
    st.markdown('<h3 class="sub-header">Developers</h3>', unsafe_allow_html=True)
    
    # Create two columns for developers
    dev_col1, dev_col2 = st.columns(2)
    
    with dev_col1:
        st.markdown("""
        <div class='developer-card'>
            <div class='developer-name'>Edi Sugiarto</div>
            <div class='developer-role'>Project Leader<br>Machine Learning Developer</div>
            <div class='developer-description'>
                Machine learning developer and researcher. Three years of experience in engineering and data field. Compiled various projects ranging from reactor modeling, defect improvement, and customer segmentation.
            </div>
            <div class='social-icons'>
                <a href='https://www.linkedin.com/in/edi-sugiarto/' target='_blank'>
                    <img src='https://cdn-icons-png.flaticon.com/512/174/174857.png' alt='LinkedIn'>
                </a>
                <a href='https://github.com/edi-sugiarto' target='_blank'>
                    <img src='https://cdn-icons-png.flaticon.com/512/25/25231.png' alt='GitHub'>
                </a>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with dev_col2:
        st.markdown("""
        <div class='developer-card'>
            <div class='developer-name'>Alin A. Adyana</div>
            <div class='developer-role'>Team Member<br>Business and Government Consultant</div>
            <div class='developer-description'>
                Policy consultant for EITI Indonesia. She has over four years of experience in data-driven writing and data analysis, accompanied with Master of Management degree from Universitas Indonesia.
            </div>
            <div class='social-icons'>
                <a href='https://www.linkedin.com/in/alina-ady/' target='_blank'>
                    <img src='https://cdn-icons-png.flaticon.com/512/174/174857.png' alt='LinkedIn'>
                </a>
                <a href='https://github.com/linschq' target='_blank'>
                    <img src='https://cdn-icons-png.flaticon.com/512/25/25231.png' alt='GitHub'>
                </a>
            </div>
        </div>
        """, unsafe_allow_html=True)


# Quotes in the second column
with col2:
    st.markdown("<div class='sub-header'>Inspiration</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='quote'>
    <p><i>"So verily, small teams with focus can move mountains."</i></p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("""
<div class='section contact'>
<img src='https://upload.wikimedia.org/wikipedia/commons/8/8c/Gmail_Icon_%282013-2020%29.svg' alt='Gmail'>
<a href='mailto:edi.sugi1996@gmail.com'>Click to email us</a>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class='section'>
<p>Developed by: <a href='https://edi-sugiarto.github.io' target='_blank'>By the numbers</a></p>
</div>
""", unsafe_allow_html=True)