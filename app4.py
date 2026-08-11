import streamlit as st
import pandas as pd

# Set professional layout configuration
st.set_page_config(page_title="KiranaFlow - Retail Ledger Pad", layout="wide")

# App Header & Branding
st.title("🔄 KiranaFlow")
st.markdown("##### *“Real-time cash flow for local retail.”*")
st.markdown("""
This prototype modernizes traditional pen-and-paper shop ledger books (*bahi khata*) 
into a high-velocity digital register pad designed specifically for local Indian shopkeepers.
""")

# Initialize session state to maintain transaction history
if 'ledger_history' not in st.session_state:
    st.session_state.ledger_history = []

# --- SIDEBAR: HIGH-VELOCITY DIGITAL REGISTER PAD ---
st.sidebar.header("📥 Quick Transaction Logger")

# 1. Enter Numeric Amount
amount = st.sidebar.number_input(
    "Enter Transaction Amount (₹):", 
    min_value=0, 
    value=0, 
    step=10,
    help="Type the calculated total amount here."
)

# 2. Action Type Selector
tx_type = st.sidebar.radio(
    "Select Transaction Type:",
    options=["CASH IN (Direct Cash Sale)", "CASH OUT (Expense/Stock Purchase)", "UDHAAR (Customer Credit Given)"]
)

# 3. Dynamic Category Assignment based on Accounting Dimension
if "CASH IN" in tx_type:
    category = st.sidebar.selectbox(
        "Revenue Stream Category:",
        options=["General Grocery", "Dairy / FMCG", "Snacks / Beverages", "Miscellaneous Sale"]
    )
    customer_name = ""
elif "CASH OUT" in tx_type:
    category = st.sidebar.selectbox(
        "Expense Allocation:",
        options=["Stock Purchase", "Shop Rent", "Electricity / Utilities", "Staff / Salary", "Miscellaneous Expense"]
    )
    customer_name = ""
else:
    # Udhaar Logic needs an entity attachment
    category = "Customer Credit Book"
    customer_name = st.sidebar.text_input(
        "Customer Name / Mobile Number:", 
        value="Customer A",
        help="Type the name or contact number of the debtor."
    )

st.sidebar.markdown("---")

# 4. Action Execution Button
if st.sidebar.button("💾 Record Transaction into Ledger"):
    if amount <br>", unsafe_allow_html=True)
if st.sidebar.button("🧹 Clear Ledger History"):
    st.session_state.ledger_history = []
    st.rerun()

# --- MAIN SCREEN: THE FINANCIAL INSIGHTS DASHBOARD ---

# Core Accounting Math Compile
total_cash_in = sum(item["Amount (₹)"] for item in st.session_state.ledger_history if item["Type"] == "CASH IN")
total_cash_out = sum(item["Amount (₹)"] for item in st.session_state.ledger_history if item["Type"] == "CASH OUT")
total_udhaar = sum(item["Amount (₹)"] for item in st.session_state.ledger_history if item["Type"] == "UDHAAR")

# Apply Core Accounting Principles to Metrics
# Revenue includes credit sales made under Udhaar
gross_revenue = total_cash_in + total_udhaar
# Liquid position only tracks real, tangible cash movement
net_cash_position = total_cash_in - total_cash_out

# Display KPIs
kpi1, kpi2, kpi3 = st.columns(3)

with kpi1:
    st.metric(
        label="Total Revenue (Gross Sales)", 
        value=f"₹{gross_revenue}"
    )

with kpi2:
    st.metric(
        label="Net Cash Position (Liquid Profit)", 
        value=f"₹{net_cash_position}",
        delta=f"Shortfall Risk" if net_cash_position < 0 else "Positive Flow",
        delta_color="normal" if net_cash_position >= 0 else "inverse"
    )

with kpi3:
    st.metric(
        label="Total Outstanding Debt (Udhaar)", 
        value=f"₹{total_udhaar}",
        help="Capital currently locked up in the market with debtors."
    )

st.markdown("---")

# Main Content Portfolio Section
st.subheader("📋 Daily Transaction Portfolio")

if st.session_state.ledger_history:
    # Render interactive matching layout rows
    for item in st.session_state.ledger_history:
        col_type, col_entity, col_amount = st.columns([2, 3, 2])
        
        with col_type:
            if item["Type"] == "CASH IN":
                st.markdown(f"🟢 **{item['Type']}**")
            elif item["Type"] == "CASH OUT":
                st.markdown(f"🟡 **{item['Type']}**")
            else:
                st.markdown(f"🔴 **{item['Type']}**")
                
        with col_entity:
            st.write(item["Allocation / Entity"])
            
        with col_amount:
            st.write(f"₹{item['Amount (₹)']}")
            
    # --- AUTOMATED DEBT RECONCILIATION MANAGER ---
    st.markdown("---")
    st.subheader("📱 Automated Debt Reconciliation Manager")
    
    # Filter only Udhaar records for the dropdown picker
    udhaar_items = [item for item in st.session_state.ledger_history if item["Type"] == "UDHAAR"]
    
    if udhaar_items:
        # Get unique names to avoid duplicates in selector
        customer_options = list(set([item["Allocation / Entity"] for item in udhaar_items]))
        selected_debtor = st.selectbox("Select Outstanding Customer to Nudge:", customer_options)
        
        # Calculate specific outstanding balance for that customer
        customer_balance = sum(item["Amount (₹)"] for item in udhaar_items if item["Allocation / Entity"] == selected_debtor)
        
        # Build institutional message template strings without forcing automatic API links
        whatsapp_msg = (
            f"Dear Customer, a pending balance of ₹{customer_balance} is currently outstanding "
            f"on your ledger at our store. Please clear it at your earliest convenience or settle via "
            f"UPI using this link: pay.kiranaflow.in/settle?m={customer_balance}"
        )
        
        st.markdown(f"**Generated Professional Nudge Draft for *{selected_debtor}*:**")
        st.info(whatsapp_msg)
        st.caption("ℹ️ *The shopkeeper can copy this exact text into WhatsApp or SMS to collect unreturned cash without any social friction.*")
    else:
        st.write("No active outstanding customer debt entries present to analyze.")
        
else:
    st.write("The active daily ledger is currently blank. Log entries on the left panel to execute your transaction matching matrix.")
