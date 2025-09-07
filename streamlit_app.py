import streamlit as st
import pickle
import numpy as np

# Load model
loaded_model = pickle.load(open('cybersecurity_model.pkl','rb'))

# Load encoders
le_protocol_type = pickle.load(open('protocol_type.pkl','rb'))
le_encryption_used = pickle.load(open('encryption_used.pkl','rb'))
le_browser_type = pickle.load(open('browser_type.pkl','rb'))

# Dropdown options from encoders
protocol_type_options = le_protocol_type.classes_.tolist()
encryption_used_options = le_encryption_used.classes_.tolist()
browser_type_options = le_browser_type.classes_.tolist()

# Streamlit App
st.title("🔐 Cyber Attack Prediction")
st.write("Enter details to predict if a network activity is a cyberattack or not.")

# Input fields
network_packet_size = st.number_input("Network Packet Size", min_value=0, value=100)
protocol_input = st.selectbox("Protocol Type", protocol_type_options)
login_attempts = st.number_input("Login Attempts", min_value=0, value=1)
session_duration = st.number_input("Session Duration", min_value=0, value=10)
encryption_input = st.radio("Encryption Used", encryption_used_options)
ip_reputation_score = st.slider("IP Reputation Score", 0.0, 1.0, step=0.1)
failed_logins = st.number_input("Failed Logins", min_value=0, value=0)
browser_input = st.selectbox("Browser Type", browser_type_options)
unusual_time_access = st.radio("Unusual Time Access", [0, 1])

# Prediction button
if st.button("🔍 Predict"):
    try:
        # Transform categorical values into numerical
        protocol_type = le_protocol_type.transform([protocol_input])[0]
        encryption_used = le_encryption_used.transform([encryption_input])[0]
        browser_type = le_browser_type.transform([browser_input])[0]
        
        # Create input array
        input_data = np.array([network_packet_size, protocol_type, login_attempts, session_duration, 
                               encryption_used, ip_reputation_score, failed_logins, browser_type, 
                               unusual_time_access]).reshape(1, -1)
        
        # Prediction
        prediction = loaded_model.predict(input_data)
        
        if prediction[0] == 1:
            st.error("🚨 **Attack Detected!**")
        else:
            st.success("✅ No Attack Detected.")
    except ValueError:
        st.warning("Invalid option. Please select from the dropdown.")
