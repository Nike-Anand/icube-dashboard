
import requests
import json

try:
    res = requests.get("http://localhost:8000/api/get-db")
    data = res.json()
    if 'error' in data:
        print(f"API Error: {data['error']}")
    else:
        print(f"Total Users: {len(data.get('users', []))}")
        admin_users = [u for u in data.get('users', []) if u.get('role') == 'admin']
        print(f"Admin Users: {len(admin_users)}")
        for u in admin_users:
            print(f"- {u['username']}: {u['password']}")
except Exception as e:
    print(f"Error connecting to API: {e}")
