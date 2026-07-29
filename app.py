
import pandas as pd
import joblib
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------- Load model & dataset --------------------
model = joblib.load("pollution_model.pkl")
model_cols = joblib.load("model_columns.pkl")

df = pd.read_csv("PB_All_2000_2021_named.csv", sep=";")

# Map columns for backward compatibility
df['id'] = df['Station_ID']
df['year'] = df['Year']
df['site_name'] = df['Water Body Name'] + " — " + df['City/District'] + ", " + df['State']

pollutants = ['O2', 'NO3', 'NO2', 'SO4', 'PO4', 'CL']

# Long names mapping for visualizations
clean_names = {
    'O2': 'Dissolved Oxygen',
    'NO3': 'Nitrate',
    'NO2': 'Nitrite',
    'SO4': 'Sulfate',
    'PO4': 'Phosphate',
    'CL': 'Chloride'
}

# Rule-based pollution status calculation
def calculate_pollution_status(pred_dict):
    o2 = pred_dict.get('O2', 0.0)
    no3 = pred_dict.get('NO3', 0.0)
    no2 = pred_dict.get('NO2', 0.0)
    so4 = pred_dict.get('SO4', 0.0)
    po4 = pred_dict.get('PO4', 0.0)
    cl = pred_dict.get('CL', 0.0)
    
    # Critical thresholds
    if o2 < 3.0 or no3 > 15.0 or no2 > 0.8 or po4 > 1.5 or cl > 500.0 or so4 > 250.0:
        return "🔴 Critical", "Critical pollution levels detected. Severe risk to aquatic ecosystem."
    # Poor thresholds
    elif o2 < 5.0 or no3 > 8.0 or no2 > 0.3 or po4 > 0.7 or cl > 250.0 or so4 > 150.0:
        return "🟠 Poor", "Poor water quality. Significant pollutant concentrations. Prompt action recommended."
    # Moderate thresholds
    elif o2 < 6.5 or no3 > 4.0 or no2 > 0.1 or po4 > 0.3 or cl > 100.0 or so4 > 80.0:
        return "🟡 Moderate", "Moderate water quality. Acceptable levels, but monitoring required."
    # Good thresholds
    else:
        return "🟢 Good", "Good water quality. All pollutant concentrations are well within safe thresholds."

# Rule-based recommendations
def get_recommendations(pred_dict):
    recs = ["Continue periodic monitoring"]
    
    # Check agricultural runoff
    if pred_dict.get('NO3', 0.0) > 4.0 or pred_dict.get('PO4', 0.0) > 0.3:
        recs.append("Reduce agricultural runoff")
        
    # Check dissolved oxygen
    if pred_dict.get('O2', 10.0) < 6.5:
        recs.append("Monitor dissolved oxygen")
        
    # Check wastewater treatment
    if pred_dict.get('NO2', 0.0) > 0.1 or pred_dict.get('SO4', 0.0) > 80.0 or pred_dict.get('CL', 0.0) > 100.0:
        recs.append("Improve wastewater treatment")
        
    return recs

# -------------------- UI Title --------------------
st.title("Water Quality — Lake & River Pollution Predictor")

st.write("Search by **River, Lake, City or State** to view and predict pollutant levels.")

# -------------------- Search Box --------------------
search_text = st.text_input("Search by River, Lake, City or State", "")

if search_text.strip():
    results = [n for n in df['site_name'].unique()
               if search_text.lower() in n.lower()]
else:
    results = sorted(df['site_name'].unique())

selected_site = st.selectbox("Select Monitoring Location", results)

# Get selected site info
site_info = df[df['site_name'] == selected_site].iloc[0]
water_body = site_info['Water Body Name']
water_type = site_info['Water Body Type']
city = site_info['City/District']
state = site_info['State']
station_id = int(site_info['Station_ID'])

# -------------------- Location Information Panel --------------------
st.markdown("### Selected Location")
loc_col1, loc_col2 = st.columns(2)
with loc_col1:
    st.write(f"**Water Body :** {water_body}")
with loc_col2:
    st.write(f"**Type :** {water_type}")

loc_col3, loc_col4 = st.columns(2)
with loc_col3:
    st.write(f"**City :** {city}")
with loc_col4:
    st.write(f"**State :** {state}")

loc_col5, loc_col6 = st.columns(2)
with loc_col5:
    st.write(f"**Station ID :** {station_id}")
with loc_col6:
    st.write(f"**Historical Data :** 2000–2025")

# -------------------- Prediction --------------------
st.subheader("Pollutant Level Prediction")

year_input = st.number_input(
    "Enter Year for Prediction",
    min_value=2000,
    max_value=2100,
    value=2025
)

if st.button("Predict"):
    if station_id is None:
        st.error("Station ID missing — cannot predict.")
    else:
        input_df = pd.DataFrame({
            'year': [year_input],
            'id': [station_id]
        })

        # One-hot encode to match model
        input_encoded = pd.get_dummies(input_df, columns=['id'])

        for col in model_cols:
            if col not in input_encoded.columns:
                input_encoded[col] = 0

        input_encoded = input_encoded[model_cols]

        predicted = model.predict(input_encoded)[0]
        pred_dict = dict(zip(pollutants, predicted))

        # Prediction Summary Section
        st.write("---")
        st.markdown("### Prediction Summary")
        ps_col1, ps_col2 = st.columns(2)
        with ps_col1:
            st.write(f"**Water Body :** {water_body}")
        with ps_col2:
            st.write(f"**Prediction Year :** {year_input}")

        st.write("#### Predicted Parameters")
        param_pairs = [(pollutants[i], pollutants[i+1]) for i in range(0, len(pollutants), 2)]
        for p1, p2 in param_pairs:
            pp_col1, pp_col2 = st.columns(2)
            with pp_col1:
                st.write(f"**{p1} :** {pred_dict[p1]:.2f} mg/L")
            with pp_col2:
                st.write(f"**{p2} :** {pred_dict[p2]:.2f} mg/L")
            
        # Pollution Status Section
        status, status_desc = calculate_pollution_status(pred_dict)
        st.write("---")
        st.markdown("### Pollution Status")
        st.write(status)
        st.caption(status_desc)
        
        # Recommendations Section
        st.write("---")
        st.markdown("### Recommendations")
        recs = get_recommendations(pred_dict)
        for r in recs:
            st.write(f"• {r}")
            
        # Inline Bar Chart
        st.write("---")
        st.markdown("#### Predicted Parameter Levels Chart")
        pred_df = pd.DataFrame({
            "Pollutant": pollutants,
            "Value": predicted
        })
        fig, ax = plt.subplots()
        sns.barplot(x="Pollutant", y="Value", data=pred_df, ax=ax, palette="viridis")
        ax.set_ylabel("Concentration (mg/L)")
        ax.set_title(f"Predicted Parameter Concentrations for {water_body} ({year_input})")
        st.pyplot(fig)

# -------------------- Statistics Panel --------------------
st.sidebar.header("📊 Statistics")

param = st.sidebar.selectbox("Choose Parameter", pollutants)

if param:
    sub_df = df[df['site_name'] == selected_site]

    st.sidebar.write("Mean:", round(sub_df[param].mean(), 2))
    st.sidebar.write("Median:", round(sub_df[param].median(), 2))
    st.sidebar.write("Standard Deviation:", round(sub_df[param].std(), 2))
    st.sidebar.write("Minimum:", sub_df[param].min())
    st.sidebar.write("Maximum:", sub_df[param].max())
    st.sidebar.write("Total Samples:", len(sub_df))

# -------------------- Visualizations --------------------
st.sidebar.header("📈 Visualizations")

option = st.sidebar.selectbox(
    "Choose Chart",
    ["Histogram", "Box Plot", "Line Chart", "Scatter Plot", "Bar Chart"]
)

site_df = df[df['site_name'] == selected_site]

if option == "Histogram":
    fig, ax = plt.subplots()
    site_df[param].hist(bins=30, color="skyblue", ax=ax)
    ax.set_title(f"Distribution of {clean_names[param]} ({param})")
    ax.set_xlabel(f"{clean_names[param]} (mg/L)")
    ax.set_ylabel("Frequency")
    st.pyplot(fig)

elif option == "Box Plot":
    fig, ax = plt.subplots()
    sns.boxplot(x=site_df[param], ax=ax, color="lightgreen")
    ax.set_title(f"Distribution Spread of {clean_names[param]} ({param})")
    ax.set_xlabel(f"{clean_names[param]} (mg/L)")
    st.pyplot(fig)

elif option == "Line Chart":
    fig, ax = plt.subplots()
    site_df.groupby("year")[param].mean().plot(ax=ax, marker='o', color="coral")
    ax.set_title(f"Trend of {clean_names[param]} ({param}) Over Years")
    ax.set_xlabel("Year")
    ax.set_ylabel(f"{clean_names[param]} (mg/L)")
    st.pyplot(fig)

elif option == "Scatter Plot":
    other_param = st.sidebar.selectbox(
        "Compare with",
        [p for p in pollutants if p != param]
    )
    fig, ax = plt.subplots()
    ax.scatter(site_df[param], site_df[other_param], alpha=0.6, color="purple")
    ax.set_xlabel(f"{clean_names[param]} ({param})")
    ax.set_ylabel(f"{clean_names[other_param]} ({other_param})")
    ax.set_title(f"Relationship Between {clean_names[param]} and {clean_names[other_param]}")
    st.pyplot(fig)

elif option == "Bar Chart":
    # Helper prediction to draw bar chart dynamically
    input_df_chart = pd.DataFrame({
        'year': [year_input],
        'id': [station_id]
    })
    input_encoded_chart = pd.get_dummies(input_df_chart, columns=['id'])
    for col in model_cols:
        if col not in input_encoded_chart.columns:
            input_encoded_chart[col] = 0
    input_encoded_chart = input_encoded_chart[model_cols]
    predicted_chart = model.predict(input_encoded_chart)[0]
    
    pred_df_chart = pd.DataFrame({
        "Pollutant": pollutants,
        "Value": predicted_chart
    })
    fig, ax = plt.subplots()
    sns.barplot(x="Pollutant", y="Value", data=pred_df_chart, ax=ax, palette="viridis")
    ax.set_ylabel("Concentration (mg/L)")
    ax.set_title(f"Predicted Pollutant Levels for {water_body} ({year_input})")
    st.pyplot(fig)

# -------------------- Footer --------------------
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #94a3b8; font-size: 13px; padding-top: 10px;">
    <b>Dataset:</b> Indian Water Quality Dataset (2000–2025) &nbsp;&bull;&nbsp; 
    <b>Model:</b> Random Forest Regressor &nbsp;&bull;&nbsp; 
    <b>Framework:</b> Python + Streamlit
</div>
""", unsafe_allow_html=True)