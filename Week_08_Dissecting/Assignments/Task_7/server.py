import sys

from mcp.server.fastmcp import FastMCP

server = FastMCP("greeting-server")

@server.tool()
def greet(name: str) -> str:
    """Return a friendly greeting."""
    message = f"Hello, {name}!"
    print(message, file=sys.stderr, flush=True)
    return message

if __name__ == "__main__":
    server.run()