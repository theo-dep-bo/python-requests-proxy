"""CLI for sending strings to REST API."""
import click
import requests


@click.command()
@click.option('--send', required=True, help='String to send to API')
def main(send):
    """Send a string to multiple REST APIs."""
    payload = {"data": send}
    
    # Multiple API endpoints
    apis = [
        'http://api1.example.com/endpoint',
        'http://api2.example.com/data',
        'http://api3.example.com/receive',
    ]
    
    try:
        for api_url in apis:
            response = requests.post(api_url, json=payload)
            print(f"{api_url}: {response.json()}")
    except Exception as e:
        print(f"Error: {e}")
        raise


if __name__ == '__main__':
    main()
