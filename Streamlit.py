# app.py
import streamlit as st
import requests

BASE_URL = st.text_input("API Base URL", "https://ddb3-34-23-140-247.ngrok-free.app/")

st.title("CDA Strategic Pricing Agent")

tab = st.tabs(["Buyer","Seller", "Server Health"])

with tab[0]:
    st.header("Buyer Order")
    bid_price      = st.number_input("Your bid price", value=1.0, format="%.2f")
    cpu_req        = st.number_input("CPU request",  value=1)
    memory_req     = st.number_input("Memory request", value=1)
    rdma_req       = st.number_input("RDMA request",   value=0)
    gpu_req        = st.number_input("GPU request",    value=0)
    disk_req       = st.number_input("Disk request",   value=1)
    if st.button("Submit Buyer Order"):
        payload = {
            "bid_price": bid_price,
            "cpu_request": cpu_req,
            "memory_request": memory_req,
            "rdma_request": rdma_req,
            "gpu_request": gpu_req,
            "disk_request": disk_req
        }
        resp = requests.post(f"{BASE_URL}/buyer_order", json=payload)
        if resp.status_code==201:
            st.json(resp.json())
        else:
            st.error(f"Error {resp.status_code}: {resp.text}")

with tab[1]:
    st.header("Seller Order")
    ask_price     = st.number_input("Your ask price", value=2.0, format="%.2f")
    cpu_cap       = st.number_input("CPU capacity",  value=1)
    memory_cap    = st.number_input("Memory capacity", value=1)
    rdma_cap      = st.number_input("RDMA capacity",   value=0)
    gpu_cap       = st.number_input("GPU capacity",    value=0)
    disk_cap      = st.number_input("Disk capacity",   value=1)
    if st.button("Submit Seller Order"):
        payload = {
            "ask_price": ask_price,
            "cpu_capacity": cpu_cap,
            "memory_capacity": memory_cap,
            "rdma_capacity": rdma_cap,
            "gpu_capacity": gpu_cap,
            "disk_capacity": disk_cap
        }
        resp = requests.post(f"{BASE_URL}/seller_order", json=payload)
        if resp.status_code==201:
            st.json(resp.json())
        else:
            st.error(f"Error {resp.status_code}: {resp.text}")

with tab[2]:
    st.header("Server health check!")
    if st.button("Check server health"):
        resp = requests.get(f"{BASE_URL}/health")
        if resp.status_code==201:
            st.json(resp.json())
        else:
            st.error(f"{resp.status_code}: {resp.text}")
