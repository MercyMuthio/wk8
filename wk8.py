import streamlit as st
import cord19_analysis

# Set page configuration
st.set_page_config(
    page_title="CORD-19 Research Dashboard",
    page_icon=":microscope:",
    layout="wide"
)

# Add a title and description
st.title("CORD-19 Research Dataset Dashboard")
st.markdown("""
This dashboard provides an analysis of the CORD-19 dataset, which contains metadata
about COVID-19 research papers. Explore the data through various visualizations and insights.
""")

# Run the analysis
cord19_analysis.main()

# Add a sidebar with filters
st.sidebar.header("Filters")
st.sidebar.info("Use these filters to customize the data view")

# Add download link for the dataset
st.sidebar.markdown("### Download Dataset")
st.sidebar.markdown("[CORD-19 Dataset on Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)")

# Add information about the app
st.sidebar.markdown("### About This App")
st.sidebar.info("""
This app was created as part of a data analysis assignment.
It demonstrates how to load, clean, analyze, and visualize
the CORD-19 research dataset using Python and Streamlit.
""")