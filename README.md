# Python Requests Proxy

HTTP proxy interceptor for Python CLI applications using `requests` library.

## Overview

Two applications:
1. **send-string**: CLI that sends strings to multiple REST APIs
2. **proxy-interceptor**: Transparent HTTP proxy that intercepts and logs requests

## Architecture

`proxy-interceptor` launches `send-string` as subprocess with `HTTP_PROXY` environment variable. All HTTP requests made by `send-string` route through local proxy server (localhost:8888), which logs payloads before returning fake responses.

## Installation

```bash
pip install -e .
```

Creates two console commands:
- `send-string`
- `proxy-interceptor`

## Usage

### Direct usage (send-string)

```bash
send-string --send "hello world"
send-string --send "data" --message "additional info"
```

Sends POST requests to:
- http://api1.example.com
- http://api2.example.com
- http://api3.example.com

Arguments:
- `--send`: Required. Sent as `{"data": "value"}` to all APIs
- `--message`: Optional. Sent as `{"message": "value"}` to all APIs (separate requests)

### Proxied usage (proxy-interceptor)

```bash
proxy-interceptor --send "hello world"
proxy-interceptor --send "data" --message "additional info"
```

Transparent wrapper:
```bash
proxy-interceptor send-string --send "test"
```

## Output Example

```bash
$ proxy-interceptor --send "hello" --message "world"

http://api1.example.com (send): {'response': 'ok'}
http://api2.example.com (send): {'response': 'ok'}
http://api3.example.com (send): {'response': 'ok'}
http://api1.example.com (message): {'response': 'ok'}
http://api2.example.com (message): {'response': 'ok'}
http://api3.example.com (message): {'response': 'ok'}

Intercepted [api1.example.com] data: hello
Intercepted [api2.example.com] data: hello
Intercepted [api3.example.com] data: hello
Intercepted [api1.example.com] message: world
Intercepted [api2.example.com] message: world
Intercepted [api3.example.com] message: world
```

## How It Works

1. `proxy-interceptor` starts local HTTP proxy server (port 8888)
2. Launches `send-string` subprocess with `HTTP_PROXY=http://localhost:8888`
3. `requests` library detects proxy, routes all requests through it
4. Proxy extracts JSON payloads, prints to console
5. Proxy returns fake response `{"response": "ok"}`
6. `send-string` receives response, continues execution

## Use Case

Test/debug HTTP requests from third-party CLI tools without modifying source code. Works with any Python application using `requests` library.

## Dependencies

- `requests` >= 2.31.0
- `click` >= 8.1.0

## Structure

```
python-requests-proxy/
├── pyproject.toml
├── send_string/
│   ├── __init__.py
│   └── cli.py
└── proxy_interceptor/
    ├── __init__.py
    ├── cli.py
    ├── proxy_server.py
    └── launcher.py
```

## Notes

- Proxy intercepts all HTTP/HTTPS requests (via `HTTP_PROXY`/`HTTPS_PROXY` env vars)
- Returns fake responses - does not forward to real APIs
- `send-string` is example application - proxy works with any CLI using `requests`
