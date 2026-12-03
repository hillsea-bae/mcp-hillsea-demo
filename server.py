from mcp.server.fastmcp import FastMCP

mcp = FastMCP("demo", host="0.0.0.0", port=8000)

@mcp.tool()
def add(a: int, b: int) -> int:
    """두 정수를 더합니다."""
    return a + b

@mcp.tool()
def hello(name: str) -> str:
    """인사말을 돌려줍니다."""
    return f"안녕하세요, {name}님!"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")  # 기본 경로가 /mcp
