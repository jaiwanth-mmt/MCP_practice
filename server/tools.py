from mcp.types import Tool , ToolResponse

class ArtithmeticTools:
    @staticmethod
    def add(a:float ,b: float)->ToolResponse:
        return ToolResponse(content={"result":a + b})

    @staticmethod
    def subtract(a:float , b:float)->ToolResponse:
        return ToolResponse(content={"result":a-b})

TOOLS =  {
    "add": Tool(
        name="add",
        description="Add two numbers",
        parameters={"type":"object",
        "properties":{"a":{"type":"number"},"b":{"type":"number"}},"required":["a","b"]},
        func=ArtithmeticTools.add
    ),
    "subtract":Tool(
        name="subtract",
        description="Subtract two numbers",
        parameters={"type":"object","properties":{"a":{"type":"number"},"b":{"type":"number"}},"required":["a" , "b"]}
    )
}