import os

import requests
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth

load_dotenv()

def get_bearer_token():
    """
    This function generates the bearer token that you will use to directly communicate with the API.
    After being generated, a token will expire in one hour and need to be replaced.
    """
    # Get the required variables from environment variables
    TOKEN_ENDPOINT = 'https://dev.api.ally.com/v1/access/token'
    api_client_key = os.getenv('SANDBOX_CLIENT_KEY')
    api_client_secret = os.getenv('SANDBOX_CLIENT_SECRET')
    
    # Set up the request data
    data = {
        'grant_type': 'client_credentials'
    }
    
    # Set up the authentication credentials
    auth = HTTPBasicAuth(api_client_key, api_client_secret)
    
    # Make the request to get the access token
    bearer_response = requests.post(TOKEN_ENDPOINT, data=data, auth=auth)
    
    # Check if the request was successful
    if bearer_response.status_code == 200:
        # Extract the access token from the response
        return bearer_response.json().get('access_token')
    else:
        raise ValueError(f"Failed to get access token. Status code: {bearer_response.status_code}")
    