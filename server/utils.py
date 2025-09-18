import pandas as pd
import pickle
import streamlit as st
from server import config

@st.cache_data
def load_final_uuid_rating():
    """Loads the final UUID rating data."""
    return pd.read_parquet(config.FINAL_UUID_RATING_PATH)

@st.cache_data
def load_userdata_named():
    """Loads the user data with named IDs."""
    return pd.read_parquet(config.USER_DATA_NAMED_PATH)

@st.cache_data
def load_final_upid_rating():
    """Loads the final UPID rating data."""
    return pd.read_parquet(config.FINAL_UPID_RATING_PATH)

@st.cache_data
def load_final_upid_rating():
    """Loads the final UPID rating data."""
    return pd.read_parquet(config.FINAL_UPID_RATING_PATH)

@st.cache_data
def load_uuid_rating_named():
    """Loads the UUID rating named data."""
    return pd.read_parquet(config.UUID_RATING_NAMED_PATH)

@st.cache_data
def load_time_per_day():
    """Loads the time per day data."""
    return pd.read_parquet(config.TIME_PER_DAY_PATH)

@st.cache_data
def load_cohort_data():
    """Loads the cohort data."""
    return pd.read_parquet(config.COHORT_DATA_PATH)

@st.cache_data
def load_user_total_activities():
    """Loads the user total activities data."""
    return pd.read_parquet(config.USER_TOTAL_ACTIVITIES_PATH)

@st.cache_data
def load_poc_data():
    """Loads and concatenates POC_1 and POC_2 data."""
    df_poc1 = pd.read_parquet(config.POC_1_PATH)
    df_poc2 = pd.read_parquet(config.POC_2_PATH)
    df_poc = pd.concat([df_poc1, df_poc2], ignore_index=True)
    df_poc['date'] = pd.to_datetime(df_poc['timestamp_TW']).dt.date
    return df_poc, df_poc1, df_poc2

@st.cache_resource
def load_model_with_rating():
    """Loads the XGBoost model pipeline with rating."""
    with open(config.XGBOOST_RATING_PIPE_PATH, 'rb') as file:
        model = pickle.load(file)
    return model

@st.cache_resource
def load_model_without_rating():
    """Loads the XGBoost model pipeline without rating."""
    with open(config.XGBOOST_NR_PIPE_PATH, 'rb') as file:
        model_nr = pickle.load(file)
    return model_nr

@st.cache_data
def load_train_performance():
    """Loads the training performance metrics."""
    return pd.read_parquet(config.TRAIN_PERFORMANCE_PATH)

def logistic_function(x, L=1, k=1, d=400, ofs=2):
    """
    Custom logistic function for ELO rating probability calculation.
    
    Args:
        x (float): The difference in ratings.
        L (int): The maximum value of the curve.
        k (int): The steepness of the curve.
        d (int): The midpoint of the curve.
        ofs (int): Offset value.
        
    Returns:
        float: The calculated probability.
    """
    power10 = 10**(-k*x/d)
    return (L+ofs) / (1 + power10+ofs)

def set_page_config_default():
    """Sets the default Streamlit page configuration."""
    st.set_page_config(layout="wide")

def apply_custom_css():
    """Applies custom CSS for consistent styling across the application."""
    st.markdown(
    """
    <style>
    .main-header {
        font-weight: bold;
        background: -webkit-linear-gradient(#003366, #4c7399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
    }
    .sub-header {
        font-weight: bold !important;
        margin-top: 20px;
        background: -webkit-linear-gradient(#003366, #4c7399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .section {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 5px;
        color: #003366; /* Navy blue color */
        margin-bottom: 20px;
    }
    .quote {
        background-color: #ffffff;
        padding: 20px;
        border-left: 5px solid #007BFF;
        border-radius: 5px;
        margin: 20px 0;
        text-align: center;
    }
    .quote p.arabic {
        font-size: 30px;
        color: #003366;
    }
    .contact {
        display: flex;
        align-items: center;
        justify-content: center;
        margin-top: 20px;
    }
    .contact img {
        width: 50px;
        margin-right: 10px;
    }
    .contact a {
        font-size: 1.2em;
        color: #007BFF;
        text-decoration: none;
    }
    .image-container {
        display: flex;
        justify-content: center;
        align-items: flex-start; /* Align items to the start to ensure they are at the top */
        height: 100%; /* Make sure the container takes up full height */
    }
    .image-container img {
        max-width: 60%; /* Adjust the percentage to make the image smaller */
        border-radius: 5px;
    }
    .developer-card {
        background-color: #ffffff;
        border: 2px solid #003366;
        border-radius: 10px;
        padding: 20px;
        margin: 10px;
        text-align: center;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    }
    .developer-name {
        font-size: 25px;
        font-weight: bold;
        color: #003366;
    }
    .developer-role {
        font-size: 18px;
        font-weight: bold;
        color: #003366;
        margin-top: 10px;
    }
    .developer-description {
        font-size: 16px;
        color: #333333;
        margin-top: 10px;
    }
    .social-icons {
        margin-top: 10px;
    }
    .social-icons img {
        width: 20px; /* Smaller icon size */
        height: 20px; /* Maintain aspect ratio */
        margin: 0 5px;
    }
    </style>
    """,
    unsafe_allow_html=True
)
    # st.markdown(
    #     """
    #     <style>
    #     .main-header {
    #         font-size: 40px;
    #         font-weight: bold;
    #         background: -webkit-linear-gradient(#003366, #4c7399);
    #         -webkit-background-clip: text;
    #         -webkit-text-fill-color: transparent;
    #     }
    #     .sub-header {
    #         font-size: 30px;
    #         font-weight: bold;
    #         margin-top: 20px;
    #         background: -webkit-linear-gradient(#003366, #4c7399);
    #         -webkit-background-clip: text;
    #         -webkit-text-fill-color: transparent;
    #     }
    #     .section {
    #         font-size: 20px;
    #         background-color: #f0f2f6;
    #         padding: 10px;
    #         border-radius: 5px;
    #         color: #003366;
    #         margin-bottom: 20px;
    #     }
    #     .image-container {
    #         display: flex;
    #         justify-content: center;
    #         align-items: flex-start;
    #         height: 100%;
    #     }
    #     .image-container img {
    #         max-width: 60%;
    #         border-radius: 5px;
    #     }
    #     </style>
    #     """,
    #     unsafe_allow_html=True,
    # )