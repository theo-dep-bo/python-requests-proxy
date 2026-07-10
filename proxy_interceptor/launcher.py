"""Launch send_string with proxy intercept."""
import os
import sys
import subprocess
import time
from .proxy_server import ProxyServer


def run_with_proxy(args):
    """Launch send-string command with HTTP proxy intercepting requests.
    
    Args:
        args: List of command-line arguments to pass to send-string
    """
    # Start proxy server
    proxy = ProxyServer(port=8888)
    proxy.start()
    
    # Give proxy time to start
    time.sleep(0.2)
    
    try:
        # Prepare environment with HTTP_PROXY
        env = os.environ.copy()
        env['HTTP_PROXY'] = 'http://localhost:8888'
        env['HTTPS_PROXY'] = 'http://localhost:8888'
        
        # Launch send-string subprocess with forwarded args
        cmd = [sys.executable, '-m', 'send_string.cli'] + args
        proc = subprocess.Popen(cmd, env=env)
        proc.wait()
        
    finally:
        # Stop proxy server
        proxy.stop()
