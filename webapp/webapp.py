#!/usr/bin/env python3
from flask import Flask, request, render_template, redirect, url_for, flash
import requests
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)  # Generates a secure random secret key

def get_server_ids(dcuuid, authheader):
    payloadurl = f"https://api.ionos.com/cloudapi/v6/datacenters/{dcuuid}/servers/"
    try:
        r = requests.get(payloadurl, headers=authheader, timeout=10)
        r.raise_for_status()  # Raise an exception for HTTP errors
        data = r.json()
        server_ids = [server['id'] for server in data['items']]
        flash(f"Retrieved {len(server_ids)} servers", 'info')
        return server_ids
    except requests.exceptions.RequestException as e:
        flash(f"Failed to retrieve servers: {e}", 'error')
        return []

def stop_server(dcuuid, server_id, authheader):
    payloadurl = f"https://api.ionos.com/cloudapi/v6/datacenters/{dcuuid}/servers/{server_id}/stop"
    try:
        r = requests.post(payloadurl, headers=authheader, timeout=10)
        r.raise_for_status()  # Raise an exception for HTTP errors
        if r.status_code == 202:
            flash(f"Successfully stopped server {server_id}", 'success')
        else:
            flash(f"Unexpected status code {r.status_code} when stopping server {server_id}", 'warning')
    except requests.exceptions.RequestException as e:
        flash(f"Failed to stop server {server_id}: {e}", 'error')

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        dcuuid = request.form['dcuuid']
        token = request.form['token']
        authheader = {'Content-Type': 'application/json', 'Authorization': f'Bearer {token}'}

        server_ids = get_server_ids(dcuuid, authheader)
        for server_id in server_ids:
            stop_server(dcuuid, server_id, authheader)

        return redirect(url_for('index'))

    return render_template('index.html')

if __name__ == '__main__':
    # Open application over internet (not only 127.0.0.1)
    app.run(host='0.0.0.0', port=5000)
    app.run(debug=True)