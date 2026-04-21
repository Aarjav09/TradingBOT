from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

def get_client():
    client = Client(
    "9Y974YTsIkGK3tWJ8enx3S6MVJr1RPIlM5QEHALEtfweMaklctXvRdMfYxgCCLyk",
    "Kr4SWO6DSmkU4OrBUczghQqY81C7zeCVE900cmCoRDH4WzZGUAz3IArmDCOOiw6Z"
)
    return client