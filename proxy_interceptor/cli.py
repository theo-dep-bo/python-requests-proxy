"""CLI entry point for proxy interceptor."""
import sys
from .launcher import run_with_proxy


def main():
    """Launch send-string with proxy intercept, forwarding all args."""
    # Get all args except script name
    args = sys.argv[1:]
    
    # Strip 'send-string' if present as first arg (for transparent usage)
    if args and args[0] == 'send-string':
        args = args[1:]
    
    run_with_proxy(args)


if __name__ == '__main__':
    main()
