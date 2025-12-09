from fastmcp import FastMCP

mcp = FastMCP(name="MyCalculator")

@mcp.tool()
def addition(a: float, b: float) -> float:
    """Retourne la somme de a et b"""
    return a + b

@mcp.tool()
def soustraction(a: float, b: float) -> float:
    """Retourne a - b"""
    return a - b

@mcp.tool()
def multiplication(a: float, b: float) -> float:
    """Retourne a * b"""
    return a * b

@mcp.tool()
def division(a: float, b: float) -> float:
    """Retourne a / b"""
    if b == 0:
        return "Erreur : division par zéro."
    return a / b

if __name__ == "__main__":
    mcp.run(transport="http")