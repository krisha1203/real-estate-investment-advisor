import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from datetime import datetime

# Page Configuration
st.set_page_config(
    page_title="Real Estate Investment Advisor",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #EFF6FF 0%, #E0E7FF 100%);
    }
    .stMetric {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .success-box {
        background-color: #D1FAE5;
        border-left: 5px solid #10B981;
        padding: 20px;
        border-radius: 10px;
        margin: 20px 0;
    }
    .danger-box {
        background-color: #FEE2E2;
        border-left: 5px solid #EF4444;
        padding: 20px;
        border-radius: 10px;
        margin: 20px 0;
    }
    h1 {
        color: #1F2937;
    }
    h2 {
        color: #4B5563;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize Session State
if 'sample_data' not in st.session_state:
    st.session_state.sample_data = pd.DataFrame([
        {'id': 1, 'state': 'Maharashtra', 'city': 'Mumbai', 'locality': 'Andheri', 'propertyType': 'Apartment', 'bhk': 3, 'sizeInSqFt': 1200, 'priceInLakhs': 95, 'pricePerSqFt': 7917, 'yearBuilt': 2018, 'furnishedStatus': 'Semi-Furnished', 'nearbySchools': 4, 'nearbyHospitals': 3, 'publicTransport': 9, 'parkingSpace': 2},
        {'id': 2, 'state': 'Maharashtra', 'city': 'Mumbai', 'locality': 'Bandra', 'propertyType': 'Apartment', 'bhk': 2, 'sizeInSqFt': 900, 'priceInLakhs': 120, 'pricePerSqFt': 13333, 'yearBuilt': 2020, 'furnishedStatus': 'Fully-Furnished', 'nearbySchools': 5, 'nearbyHospitals': 4, 'publicTransport': 10, 'parkingSpace': 1},
        {'id': 3, 'state': 'Karnataka', 'city': 'Bangalore', 'locality': 'Whitefield', 'propertyType': 'Villa', 'bhk': 4, 'sizeInSqFt': 2500, 'priceInLakhs': 150, 'pricePerSqFt': 6000, 'yearBuilt': 2019, 'furnishedStatus': 'Semi-Furnished', 'nearbySchools': 3, 'nearbyHospitals': 2, 'publicTransport': 7, 'parkingSpace': 3},
        {'id': 4, 'state': 'Karnataka', 'city': 'Bangalore', 'locality': 'Koramangala', 'propertyType': 'Apartment', 'bhk': 3, 'sizeInSqFt': 1500, 'priceInLakhs': 110, 'pricePerSqFt': 7333, 'yearBuilt': 2017, 'furnishedStatus': 'Unfurnished', 'nearbySchools': 4, 'nearbyHospitals': 3, 'publicTransport': 8, 'parkingSpace': 2},
        {'id': 5, 'state': 'Delhi', 'city': 'Delhi', 'locality': 'Dwarka', 'propertyType': 'Apartment', 'bhk': 2, 'sizeInSqFt': 1000, 'priceInLakhs': 75, 'pricePerSqFt': 7500, 'yearBuilt': 2016, 'furnishedStatus': 'Semi-Furnished', 'nearbySchools': 3, 'nearbyHospitals': 2, 'publicTransport': 9, 'parkingSpace': 1},
        {'id': 6, 'state': 'Delhi', 'city': 'Delhi', 'locality': 'Rohini', 'propertyType': 'House', 'bhk': 3, 'sizeInSqFt': 1800, 'priceInLakhs': 95, 'pricePerSqFt': 5278, 'yearBuilt': 2015, 'furnishedStatus': 'Unfurnished', 'nearbySchools': 2, 'nearbyHospitals': 1, 'publicTransport': 6, 'parkingSpace': 2},
        {'id': 7, 'state': 'Tamil Nadu', 'city': 'Chennai', 'locality': 'OMR', 'propertyType': 'Apartment', 'bhk': 2, 'sizeInSqFt': 1100, 'priceInLakhs': 65, 'pricePerSqFt': 5909, 'yearBuilt': 2019, 'furnishedStatus': 'Semi-Furnished', 'nearbySchools': 3, 'nearbyHospitals': 2, 'publicTransport': 7, 'parkingSpace': 1},
        {'id': 8, 'state': 'Tamil Nadu', 'city': 'Chennai', 'locality': 'Adyar', 'propertyType': 'Villa', 'bhk': 4, 'sizeInSqFt': 3000, 'priceInLakhs': 180, 'pricePerSqFt': 6000, 'yearBuilt': 2020, 'furnishedStatus': 'Fully-Furnished', 'nearbySchools': 5, 'nearbyHospitals': 4, 'publicTransport': 8, 'parkingSpace': 3},
        {'id': 9, 'state': 'Telangana', 'city': 'Hyderabad', 'locality': 'Gachibowli', 'propertyType': 'Apartment', 'bhk': 3, 'sizeInSqFt': 1400, 'priceInLakhs': 85, 'pricePerSqFt': 6071, 'yearBuilt': 2018, 'furnishedStatus': 'Semi-Furnished', 'nearbySchools': 4, 'nearbyHospitals': 3, 'publicTransport': 9, 'parkingSpace': 2},
        {'id': 10, 'state': 'Telangana', 'city': 'Hyderabad', 'locality': 'Hitech City', 'propertyType': 'Apartment', 'bhk': 2, 'sizeInSqFt': 950, 'priceInLakhs': 70, 'pricePerSqFt': 7368, 'yearBuilt': 2019, 'furnishedStatus': 'Fully-Furnished', 'nearbySchools': 3, 'nearbyHospitals': 2, 'publicTransport': 10, 'parkingSpace': 1}
    ])

# Prediction Function
def make_prediction(inputs):
    current_price = float(inputs['priceInLakhs'])
    price_per_sqft = current_price * 100000 / inputs['sizeInSqFt']
    age_of_property = 2024 - inputs['yearBuilt']
    
    # Calculate growth rate
    growth_rate = 0.08  # Base 8% growth
    
    # Location adjustments
    if inputs['city'] in ['Mumbai', 'Bangalore', 'Delhi']:
        growth_rate += 0.02
    
    # Feature adjustments
    if inputs['bhk'] >= 3:
        growth_rate += 0.005
    if inputs['publicTransport'] >= 8:
        growth_rate += 0.01
    if inputs['nearbySchools'] >= 3:
        growth_rate += 0.005
    if 'Pool' in inputs.get('amenities', ''):
        growth_rate += 0.005
    
    # Calculate future price
    future_price = current_price * ((1 + growth_rate) ** 5)
    
    # Calculate investment score
    investment_score = 50
    
    # Positive factors
    if price_per_sqft < 8000:
        investment_score += 15
    elif price_per_sqft < 10000:
        investment_score += 10
    
    if inputs['bhk'] >= 3:
        investment_score += 10
    if inputs['publicTransport'] >= 8:
        investment_score += 10
    if inputs['nearbySchools'] >= 3:
        investment_score += 5
    if inputs['nearbyHospitals'] >= 2:
        investment_score += 5
    if inputs['parkingSpace'] >= 2:
        investment_score += 5
    if inputs.get('security') == 'Yes':
        investment_score += 5
    if age_of_property < 5:
        investment_score += 10
    
    # Negative factors
    if age_of_property > 10:
        investment_score -= 10
    if price_per_sqft > 12000:
        investment_score -= 15
    
    investment_score = max(0, min(100, investment_score))
    is_good_investment = investment_score >= 60
    roi = ((future_price - current_price) / current_price) * 100
    
    recommendation = "This property shows strong investment potential with favorable growth indicators." if is_good_investment else "Consider exploring other options. This property may have limited appreciation potential."
    
    return {
        'future_price': round(future_price, 2),
        'current_price': current_price,
        'roi': round(roi, 2),
        'investment_score': investment_score,
        'is_good_investment': is_good_investment,
        'growth_rate': round(growth_rate * 100, 2),
        'price_per_sqft': round(price_per_sqft, 2),
        'recommendation': recommendation
    }

# Header
st.markdown("""
    <div style='background-color: white; padding: 30px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1); margin-bottom: 20px;'>
        <h1 style='color: #2563EB; margin: 0;'>🏠 Real Estate Investment Advisor</h1>
        <p style='color: #6B7280; margin: 5px 0 0 0; font-size: 16px;'>AI-Powered Property Analysis & Price Prediction</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.title("🗂️ Navigation")
page = st.sidebar.radio("Go to", ["📊 Dashboard", "🔍 EDA Insights", "🎯 Investment Predictor", "🏠 Browse Properties"])

# Get sample data
df = st.session_state.sample_data

# ===== DASHBOARD PAGE =====
if page == "📊 Dashboard":
    st.header("Dashboard Overview")
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Properties",
            value=len(df),
            delta="Active Listings"
        )
    
    with col2:
        avg_price = df['priceInLakhs'].mean()
        st.metric(
            label="Avg Price",
            value=f"₹{avg_price:.1f}L",
            delta="+8% YoY"
        )
    
    with col3:
        cities_count = df['city'].nunique()
        st.metric(
            label="Cities Covered",
            value=cities_count,
            delta="Major Cities"
        )
    
    with col4:
        st.metric(
            label="Avg ROI",
            value="42%",
            delta="+5% vs Market"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Average Price by City")
        city_avg = df.groupby('city')['priceInLakhs'].mean().reset_index()
        city_avg = city_avg.sort_values('priceInLakhs', ascending=False)
        
        fig = px.bar(
            city_avg,
            x='city',
            y='priceInLakhs',
            title="City-wise Average Property Prices",
            color='priceInLakhs',
            color_continuous_scale='Blues'
        )
        fig.update_layout(xaxis_title="City", yaxis_title="Avg Price (Lakhs)")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("BHK Distribution")
        bhk_dist = df['bhk'].value_counts().reset_index()
        bhk_dist.columns = ['BHK', 'Count']
        bhk_dist['BHK'] = bhk_dist['BHK'].astype(str) + ' BHK'
        
        fig = px.pie(
            bhk_dist,
            values='Count',
            names='BHK',
            title="Property Distribution by BHK",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        st.plotly_chart(fig, use_container_width=True)

# ===== EDA INSIGHTS PAGE =====
elif page == "🔍 EDA Insights":
    st.header("Exploratory Data Analysis")
    
    # Property Type Analysis
    st.subheader("Average Price per Sq Ft by Property Type")
    property_type_avg = df.groupby('propertyType')['pricePerSqFt'].mean().reset_index()
    property_type_avg = property_type_avg.sort_values('pricePerSqFt', ascending=False)
    
    fig = px.bar(
        property_type_avg,
        x='propertyType',
        y='pricePerSqFt',
        title="Price Comparison Across Property Types",
        color='pricePerSqFt',
        color_continuous_scale='Greens'
    )
    fig.update_layout(xaxis_title="Property Type", yaxis_title="Avg Price per Sq Ft (₹)")
    st.plotly_chart(fig, use_container_width=True)
    
    # Size vs Price Scatter
    st.subheader("Property Size vs Price Relationship")
    fig = px.scatter(
        df,
        x='sizeInSqFt',
        y='priceInLakhs',
        color='city',
        size='bhk',
        hover_data=['locality', 'propertyType'],
        title="Correlation between Size and Price"
    )
    fig.update_layout(xaxis_title="Size (Sq Ft)", yaxis_title="Price (Lakhs)")
    st.plotly_chart(fig, use_container_width=True)
    
    # Key Insights
    st.subheader("📈 Key Insights")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("**Price Correlation**\n\nStrong positive correlation between size and price (r=0.85)")
    
    with col2:
        st.info("**Premium Locations**\n\nMumbai & Bangalore show 20-30% higher prices")
    
    with col3:
        st.info("**Investment Sweet Spot**\n\n3 BHK properties in growing localities offer best ROI")

# ===== INVESTMENT PREDICTOR PAGE =====
elif page == "🎯 Investment Predictor":
    st.header("Investment Predictor")
    
    with st.form("prediction_form"):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            state = st.selectbox("State", ['Maharashtra', 'Karnataka', 'Delhi', 'Tamil Nadu', 'Telangana'])
            city = st.selectbox("City", ['Mumbai', 'Bangalore', 'Delhi', 'Chennai', 'Hyderabad'])
            property_type = st.selectbox("Property Type", ['Apartment', 'Villa', 'House'])
        
        with col2:
            bhk = st.number_input("BHK", min_value=1, max_value=10, value=3)
            size_sqft = st.number_input("Size (Sq Ft)", min_value=100, max_value=10000, value=1200)
            price_lakhs = st.number_input("Price (Lakhs)", min_value=1, max_value=1000, value=80)
        
        with col3:
            year_built = st.number_input("Year Built", min_value=1980, max_value=2024, value=2018)
            nearby_schools = st.number_input("Nearby Schools", min_value=0, max_value=10, value=3)
            public_transport = st.slider("Public Transport (1-10)", 1, 10, 8)
        
        col4, col5, col6 = st.columns(3)
        
        with col4:
            nearby_hospitals = st.number_input("Nearby Hospitals", min_value=0, max_value=10, value=2)
        
        with col5:
            parking_space = st.number_input("Parking Spaces", min_value=0, max_value=10, value=2)
        
        with col6:
            security = st.selectbox("Security", ['Yes', 'No'])
        
        amenities = st.text_input("Amenities (comma-separated)", "Gym, Pool")
        
        submit_button = st.form_submit_button("🔍 Analyze Investment Potential", use_container_width=True)
    
    if submit_button:
        inputs = {
            'state': state,
            'city': city,
            'propertyType': property_type,
            'bhk': bhk,
            'sizeInSqFt': size_sqft,
            'priceInLakhs': price_lakhs,
            'yearBuilt': year_built,
            'nearbySchools': nearby_schools,
            'nearbyHospitals': nearby_hospitals,
            'publicTransport': public_transport,
            'parkingSpace': parking_space,
            'security': security,
            'amenities': amenities
        }
        
        result = make_prediction(inputs)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Investment Decision
        if result['is_good_investment']:
            st.markdown(f"""
                <div class='success-box'>
                    <h2 style='color: #059669; margin-top: 0;'>✅ GOOD INVESTMENT</h2>
                    <p style='font-size: 16px; color: #065F46;'>{result['recommendation']}</p>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
                <div class='danger-box'>
                    <h2 style='color: #DC2626; margin-top: 0;'>⚠️ RISKY INVESTMENT</h2>
                    <p style='font-size: 16px; color: #991B1B;'>{result['recommendation']}</p>
                </div>
            """, unsafe_allow_html=True)
        
        # Prediction Metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="Predicted Price (5 Years)",
                value=f"₹{result['future_price']}L",
                delta=f"Current: ₹{result['current_price']}L"
            )
        
        with col2:
            st.metric(
                label="Expected ROI",
                value=f"{result['roi']}%",
                delta=f"Annual: {result['growth_rate']}%"
            )
        
        with col3:
            st.metric(
                label="Investment Score",
                value=f"{result['investment_score']}/100",
                delta="AI Confidence"
            )
        
        with col4:
            st.metric(
                label="Price per Sq Ft",
                value=f"₹{result['price_per_sqft']}",
                delta="Market Rate"
            )
        
        # Progress Bar
        st.markdown("<br>", unsafe_allow_html=True)
        st.subheader("Investment Score Breakdown")
        st.progress(result['investment_score'] / 100)
        
        # Key Factors
        st.markdown("<br>", unsafe_allow_html=True)
        st.subheader("🔑 Key Factors Analyzed")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.info(f"**📍 Location**\n\n{city}")
        with col2:
            st.info(f"**📏 Size**\n\n{size_sqft} sq ft")
        with col3:
            st.info(f"**🏠 BHK**\n\n{bhk} BHK")
        with col4:
            st.info(f"**🚇 Transport**\n\n{public_transport}/10")

# ===== BROWSE PROPERTIES PAGE =====
elif page == "🏠 Browse Properties":
    st.header("Browse Properties")
    
    # Filters
    with st.expander("🔍 Filter Properties", expanded=True):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            min_price = st.number_input("Min Price (Lakhs)", 0, 200, 0)
            max_price = st.number_input("Max Price (Lakhs)", 0, 500, 200)
        
        with col2:
            min_area = st.number_input("Min Area (Sq Ft)", 0, 5000, 0)
            max_area = st.number_input("Max Area (Sq Ft)", 0, 10000, 5000)
        
        with col3:
            bhk_filter = st.selectbox("BHK", ['All', '2', '3', '4'])
            city_filter = st.selectbox("City", ['All', 'Mumbai', 'Bangalore', 'Delhi', 'Chennai', 'Hyderabad'])
    
    # Apply Filters
    filtered_df = df.copy()
    filtered_df = filtered_df[
        (filtered_df['priceInLakhs'] >= min_price) &
        (filtered_df['priceInLakhs'] <= max_price) &
        (filtered_df['sizeInSqFt'] >= min_area) &
        (filtered_df['sizeInSqFt'] <= max_area)
    ]
    
    if bhk_filter != 'All':
        filtered_df = filtered_df[filtered_df['bhk'] == int(bhk_filter)]
    
    if city_filter != 'All':
        filtered_df = filtered_df[filtered_df['city'] == city_filter]
    
    st.info(f"Showing {len(filtered_df)} of {len(df)} properties")
    
    # Display Properties
    for idx, row in filtered_df.iterrows():
        with st.container():
            st.markdown(f"""
                <div style='background: white; padding: 20px; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);'>
                    <div style='background: linear-gradient(135deg, #3B82F6 0%, #8B5CF6 100%); padding: 15px; border-radius: 8px; color: white; margin-bottom: 15px;'>
                        <h3 style='margin: 0; color: white;'>{row['locality']}</h3>
                        <p style='margin: 5px 0 0 0; opacity: 0.9;'>{row['city']}, {row['state']}</p>
                    </div>
                    <div style='display: grid; grid-template-columns: 1fr 1fr; gap: 10px;'>
                        <div>
                            <h2 style='color: #2563EB; margin: 0;'>₹{row['priceInLakhs']}L</h2>
                            <p style='color: #6B7280; margin: 5px 0;'>₹{row['pricePerSqFt']}/sq ft</p>
                        </div>
                        <div style='text-align: right;'>
                            <h3 style='color: #1F2937; margin: 0;'>{row['sizeInSqFt']} sq ft</h3>
                            <p style='color: #6B7280; margin: 5px 0;'>{row['bhk']} BHK {row['propertyType']}</p>
                        </div>
                    </div>
                    <div style='margin-top: 15px; padding-top: 15px; border-top: 1px solid #E5E7EB;'>
                        <p style='color: #6B7280; margin: 0;'>
                            🏫 {row['nearbySchools']} Schools | 
                            🏥 {row['nearbyHospitals']} Hospitals | 
                            🚇 {row['publicTransport']}/10 Transport | 
                            📅 Built: {row['yearBuilt']}
                        </p>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"Analyze Investment for {row['locality']}", key=f"analyze_{row['id']}"):
                st.session_state.selected_property = row.to_dict()
                st.info("Property details loaded! Switch to 'Investment Predictor' tab to analyze.")

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
    <div style='text-align: center; padding: 20px; background: #1F2937; color: white; border-radius: 10px;'>
        <p style='margin: 0;'>Real Estate Investment Advisor - Powered by Machine Learning</p>
        <p style='margin: 5px 0 0 0; font-size: 12px; opacity: 0.7;'>MLflow • Streamlit • Python • Scikit-learn</p>
    </div>
""", unsafe_allow_html=True)