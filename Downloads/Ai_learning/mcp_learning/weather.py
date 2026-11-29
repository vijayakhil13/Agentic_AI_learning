from mcp.server.fastmcp import FastMCP
mcp=FastMCP("Weather")
@mcp.tool()
def get_weather(location:str)->str:
    """summary 
    Get the weather of a location"""
    return f"The weather of {location} is sunny"
if __name__=="__main__":
    mcp.run(transport="streamable-http")