
import streamlit as st  
import requests

st.title("Apparel Store")

#barcode dicti
BARCODE_MAP = {
    "1111": 16,
    "2222": 17,
    "3333": 18,
    "4444": 19,
    "5555": 20
}

#stock dicti
if "stock" not in st.session_state:  
    st.session_state.stock = {  
        "2222": 8,
        "3333": 12,
        "4444": 5,     
        "5555": 7
    }

#currency converter api
with st.expander("Currency Converter"):
    amount = st.number_input("Amount:")
    choice = st.selectbox("Convert:", ["USD to INR", "INR to USD"]) 

    if st.button("Convert Currency"):
        data = requests.get("https://open.er-api.com/v6/latest/USD").json()
        rate = data["rates"]["INR"]
        
        if choice == "USD to INR":
            converted = amount * rate
        else:
            converted = amount / rate

        st.success(f"Converted Amount = {converted:.2f}")



#stock displ sec
st.header("Items in Stock")

for x, y in st.session_state.stock.items():
    st.write(f"Barcode: {x} -  Stock: {y}")

#barcode
st.header("Enter Barcode")

barcode = st.text_input("Barcode:")

if barcode:
    if barcode in BARCODE_MAP:
        pid = BARCODE_MAP[barcode]

        product = requests.get(
            f"https://fakestoreapi.com/products/{pid}"
        ).json()

        st.subheader(product["title"])
        st.image(product["image"], width=200)

        st.write(f"Stock Left: {st.session_state.stock[barcode]}") 

        if st.button("Show Details"):
            st.write(product["category"])
            st.write(product["price"])
            st.write(product["description"])

        if st.button("Buy"):
            if st.session_state.stock[barcode] > 0:
                st.session_state.stock[barcode] -= 1
                st.success("PRODUCT PURCHASED")
            else:
                st.error("Out of stock ")
    else:
        st.error("Invalid barcode")
