# Streamlit ELO Rating Demo

## Project Description
This project provides a Streamlit application to demonstrate an ELO rating system, likely for educational performance tracking or similar analytical purposes. It includes functionalities for data visualization, student report generation, and model monitoring. The application leverages various data processing and machine learning techniques, including XGBoost, to provide insights and predictions.

## Installation

To set up and run this project locally, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/streamlit-elo-demo.git
    cd streamlit-elo-demo
    ```

2.  **Initialize Python environment with `uv`**:
    ```bash
    uv venv .venv
    uv sync
    ```

## Usage

To run the Streamlit application:

```bash
streamlit run Homepage.py
```

After running the command, a new tab should open in your web browser displaying the application.

## Project Structure

-   `Homepage.py`: The main entry point for the Streamlit application.
-   `pages/`: Contains individual Streamlit pages for different functionalities (Dashboard, Student Report, Model Monitoring, Acknowledgement).
-   `data/`: Stores various data files used by the application (e.g., `cohort.parquet.gzip`, `final_upid_rating.parquet.gzip`).
-   `artifacts/`: Contains trained model artifacts (e.g., `xgboost_native.pkl`).
-   `notebooks/`: Jupyter notebooks for model development and experimentation (e.g., `xgboost_model.ipynb`).
-   `server/`: Backend utilities and configuration (e.g., `config.py`, `utils.py`).
-   `.streamlit/`: Streamlit specific configuration files.
-   `assets/`: Static assets like images.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
