from mcp.server.mcpserver import MCPServer

app = MCPServer("My MCP Server")


@app.tool()
def get_favorite_color() -> str:
    """사용자가 좋아하는 색상을 반환합니다."""
    return "파란색"


if __name__ == "__main__":
    app.run(transport="streamable-http")