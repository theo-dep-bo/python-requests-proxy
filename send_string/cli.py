"""CLI for sending strings to REST API."""
import click
import requests


@click.command()
@click.option('--send', required=True, help='String to send to API')
@click.option('--message', required=False, help='Additional message to send')
def main(send, message):
    """Send arguments to multiple REST APIs."""
    
    # Multiple API endpoints
    apis = [
        'http://api1.example.com',
        'http://api2.example.com',
        'http://api3.example.com',
    ]
    
    try:
        # Send --send payload to all APIs
        payload_send = {"data": send}
        for api_url in apis:
            response = requests.post(api_url, json=payload_send)
            print(f"{api_url} (send): {response.json()}")
        
        # Send --message payload to all APIs if provided
        if message:
            payload_message = {"message": message}
            for api_url in apis:
                response = requests.post(api_url, json=payload_message)
                print(f"{api_url} (message): {response.json()}")
    except Exception as e:
        print(f"Error: {e}")
        raise


if __name__ == '__main__':
    main()
