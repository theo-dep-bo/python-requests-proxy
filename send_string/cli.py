"""CLI for sending strings to REST API."""
import click
import requests


@click.command()
@click.option('--send', required=True, help='String to send to API')
def main(send):
    """Send a string to example.com REST API."""
    payload = {"data": send}
    
    try:
        response = requests.post('http://example.com/api', json=payload)
        print(response.json())
    except Exception as e:
        print(f"Error: {e}")
        raise


if __name__ == '__main__':
    main()
