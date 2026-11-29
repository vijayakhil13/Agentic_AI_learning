from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Math")
@mcp.tool()
def add(a:int,b:int)->int:
    """summary 
    Add two numbers together"""
    return a+b
@mcp.tool()
def multiply(a:int,b:int)->int:
    """summary 
    Multiply two numbers together"""
    return a*b
@mcp.tool()
def subtract(a:int,b:int)->int:
    """summary 
    Subtract two numbers together"""
    return a-b
@mcp.tool()
def divide(a:int,b:int)->float:
    """summary 
    Divide two numbers together"""
    return a/b
# The Transport="stdio" arguments tells the server to use the standard input/putput(stdin,stdout) to receive and respond to tool function calls  
if __name__=="__main__":
    mcp.run(transport="stdio")