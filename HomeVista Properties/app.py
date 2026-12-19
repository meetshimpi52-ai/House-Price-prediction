import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("house_price_prediction.pkl")

st.title("🏠 House Price Prediction")

# Numerical Inputs
ms_subclass = st.number_input("MS SubClass", value=20)
lot_area = st.number_input("Lot Area", value=9000)
overall_cond = st.slider("Overall Condition", 1, 10, 5)
year_built = st.number_input("Year Built", value=2000)
year_remod = st.number_input("Year Remodeled", value=2005)
bsmt_fin_sf2 = st.number_input("Basement Finished SF2", value=0.0)
total_bsmt_sf = st.number_input("Total Basement SF", value=800.0)

# Categorical Inputs
ms_zoning = st.selectbox("MS Zoning", ["RL", "RM", "FV", "RH"])
lot_config = st.selectbox("Lot Config", ["Inside", "Corner", "CulDSac", "FR2", "FR3"])
bldg_type = st.selectbox("Building Type", ["1Fam", "2fmCon", "Duplex", "Twnhs", "TwnhsE"])
exterior = st.selectbox(
    "Exterior",
    [
        "VinylSd","MetalSd","Wd Sdng","HdBoard","Plywood","CemntBd",
        "BrkFace","Stucco","WdShing","Stone","AsphShn",
        "BrkComm","CBlock","ImStucc"
    ]
)

# Create input dataframe
data = {
    "MSSubClass": ms_subclass,
    "LotArea": lot_area,
    "OverallCond": overall_cond,
    "YearBuilt": year_built,
    "YearRemodAdd": year_remod,
    "BsmtFinSF2": bsmt_fin_sf2,
    "TotalBsmtSF": total_bsmt_sf,

    "MSZoning_FV": False,
    "MSZoning_RH": False,
    "MSZoning_RL": False,
    "MSZoning_RM": False,

    "LotConfig_CulDSac": False,
    "LotConfig_FR2": False,
    "LotConfig_FR3": False,
    "LotConfig_Inside": False,

    "BldgType_2fmCon": False,
    "BldgType_Duplex": False,
    "BldgType_Twnhs": False,
    "BldgType_TwnhsE": False,

    "Exterior1st_AsphShn": False,
    "Exterior1st_BrkComm": False,
    "Exterior1st_BrkFace": False,
    "Exterior1st_CBlock": False,
    "Exterior1st_CemntBd": False,
    "Exterior1st_HdBoard": False,
    "Exterior1st_ImStucc": False,
    "Exterior1st_MetalSd": False,
    "Exterior1st_Plywood": False,
    "Exterior1st_Stone": False,
    "Exterior1st_Stucco": False,
    "Exterior1st_VinylSd": False,
    "Exterior1st_Wd Sdng": False,
    "Exterior1st_WdShing": False,
}

# One-hot encoding
if ms_zoning != "C":
    key = f"MSZoning_{ms_zoning}"
    if key in data:
        data[key] = True

if lot_config != "Corner":
    key = f"LotConfig_{lot_config}"
    if key in data:
        data[key] = True

if bldg_type != "1Fam":
    key = f"BldgType_{bldg_type}"
    if key in data:
        data[key] = True

key = f"Exterior1st_{exterior}"
if key in data:
    data[key] = True

input_df = pd.DataFrame([data])

# Predict
if st.button("Predict Price"):
    prediction = model.predict(input_df)[0]
    st.success(f"Predicted House Price: ₹ {prediction:,.2f}")