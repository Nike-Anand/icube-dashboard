
from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv('backend/.env')

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase = create_client(url, key)

try:
    print("Resetting Admin Password...")
    # Update both possible admin records if they exist
    res = supabase.table("users").update({"password": "123"}).eq("username", "admin").execute()
    print(f"Update Result: {res.data}")
    
    # Also ensure there's a commission user with plain text pass
    res_comm = supabase.table("users").update({"password": "comm123"}).eq("username", "commission").execute()
    print(f"Commission Update Result: {res_comm.data}")
    
    print("Done.")
except Exception as e:
    print(f"Error: {e}")
