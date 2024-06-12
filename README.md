# README #

Python script to stop ALL IONOS Cloud Enterprise Servers automatically on a specific DC.   
There is a command line version `stop_all_servers.py` and a web version `webapp.py` which uses Flask.  

### Notes

- The scripts will try to turn off ANY server available in the DC, even the ones that cannot be turned off (e.g. Cubes).
- There are no checks to see if a server is already offline. As long as the STOP API call returns 200, it will say "Successful".
- It has been created to make quicker the shutdown of a whole infrastructure, mainly for labs and demostration purposes.  
- USE AT YOUR OWN RISK.  

## Requirements

### OS requirements
- Debian or Ubuntu OS
- Python version 3 or above
- `token` file (only for the command line version): this should include a valid token.

You can generate a new token via DCD > Management > Token Management

## How to use it
To use the command line version, you simply run `./stop_all_servers.py UUID`.   

To run the web version, you need to get into the `webapp` folder and run `webapp.py`. Once the script is runnning, you should be able to reach the public IP of your server on port 5000. This port needs to be open on the firewall.  
If you want to simply test and run the web version locally, you can remove or comment out the line `app.run(host='0.0.0.0', port=5000)` within the `webapp.py` script, restoring the default behaviour of listening only on `127.0.0.1`.  

## Disclaimer:

The code provided here are for educational and demonstration purposes only. 
The author does not assume any responsibility or liability for any misuse or 
damage caused by these scripts. Users are solely responsible for any actions 
taken using these scripts. It is the user's responsibility to ensure that they 
have the necessary permissions and authorizations before running these scripts 
on any system or network. Use at your own risk.