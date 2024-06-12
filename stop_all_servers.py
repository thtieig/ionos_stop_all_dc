#!/usr/bin/env python3

import requests
import argparse


with open('token', 'r') as file:
    token = file.read().rstrip()

authheader = {'Content-Type': 'application/json', 'Authorization': 'Bearer {}'.format(token)}
#######################################################################################################################################


# Function to get server IDs
def get_server_ids(dcuuid, authheader):
    payloadurl = f"https://api.ionos.com/cloudapi/v6/datacenters/{dcuuid}/servers/"
    r = requests.get(payloadurl, headers=authheader)
    
    if r.status_code == 200:
        data = r.json()
        server_ids = [server['id'] for server in data['items']]
        return server_ids
    else:
        print(f"Failed to retrieve servers: {r.status_code} - {r.text}")
        return []

# Function to stop a server
def stop_server(dcuuid, server_id, authheader):
    payloadurl = f"https://api.ionos.com/cloudapi/v6/datacenters/{dcuuid}/servers/{server_id}/stop"
    r = requests.post(payloadurl, headers=authheader)
    
    if r.status_code == 202:
        print(f"Successfully stopped server {server_id}")
    else:
        print(f"Failed to stop server {server_id}: {r.status_code} - {r.text}")

# Main function to get server IDs and stop each one
def main(dcuuid):
    server_ids = get_server_ids(dcuuid, authheader)
    for server_id in server_ids:
        stop_server(dcuuid, server_id, authheader)

#######################################################################################################################################

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Stop all servers in a specified datacenter.')
    parser.add_argument('dcuuid', type=str, help='The UUID of the datacenter')
    args = parser.parse_args()

    main(args.dcuuid)
