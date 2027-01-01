The **Model Context Protocol** (MCP) is an open standard for connecting AI applications to tools and data, so a tool is written once and works with many applications.

**You need:** [[Designing Tools for Agent Reliability]].

*Last reviewed January 2027.*

![An application talks to several MCP servers, each wrapping a system.](_figures/mcp.svg)

## The problem it solves

Without a standard, connecting 4 applications to 5 systems means up to 20 separate integrations. With one, each application implements the client once and each system one server: 9 pieces. The same server then works in any compatible application.

## The pieces

| Piece | Is |
| --- | --- |
| **host** | the AI application the user runs |
| **client** | the part of the host that speaks to one server |
| **server** | a program offering tools, resources (data to read) and prompts |

Messages are JSON-RPC, carried over **stdio** (a local program) or **Streamable HTTP** (a remote service).

## Listing and calling a tool

A toy that follows the message shapes of the [specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) for two methods. It is not a complete server.

```python
import json
TOOLS = [{"name": "add", "description": "Add two numbers.",
          "inputSchema": {"type": "object", "required": ["a", "b"],
                          "properties": {"a": {"type": "number"}, "b": {"type": "number"}}}}]

def server(request):
    method, params = request["method"], request["params"]
    if method == "tools/list":
        result = {"resultType": "complete", "tools": TOOLS, "ttlMs": 300000, "cacheScope": "public"}
    elif method == "tools/call" and params["name"] == "add":
        total = params["arguments"]["a"] + params["arguments"]["b"]
        result = {"resultType": "complete", "content": [{"type": "text", "text": str(total)}], "isError": False}
    else:
        return {"jsonrpc": "2.0", "id": request["id"], "error": {"code": -32602, "message": "unknown"}}
    return {"jsonrpc": "2.0", "id": request["id"], "result": result}

meta = {"io.modelcontextprotocol/protocolVersion": "2026-07-28",          # sent with every request
        "io.modelcontextprotocol/clientCapabilities": {}}
listing = server({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": meta}})
print([t["name"] for t in listing["result"]["tools"]])
call = {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
        "params": {"name": "add", "arguments": {"a": 2, "b": 3}, "_meta": meta}}
print(json.dumps(server(call)))
```

```output
['add']
{"jsonrpc": "2.0", "id": 2, "result": {"resultType": "complete", "content": [{"type": "text", "text": "5"}], "isError": false}}
```

Use an [official SDK](https://modelcontextprotocol.io/docs/sdk) for a real server.

## Reading the exchange

The client first asks what exists (`tools/list`) and receives names, descriptions and input schemas. Those go to the model. When the model picks `add`, the client sends `tools/call` with the arguments and returns the content to the model. Two kinds of failure are reported differently: a protocol error (unknown method or tool) comes back as `error`, while a tool that ran and failed returns a result with `isError` set, so the model can read what went wrong and react.

## What changed in 2026

The [2026-07-28 revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) made the protocol **stateless**: the opening handshake and protocol-level sessions were removed, and every request carries its version and capabilities. It **deprecated** the roots, sampling and logging features and the old HTTP+SSE transport. Older tutorials describe the earlier design. The protocol is revised often, so check the current version.

## Trust

A server's **descriptions and results enter your model's context**. A hostile or careless server can plant instructions, ask for more data than it needs, or change a tool after you approved it. Install servers as carefully as any software, give them the least access, and keep a person able to refuse calls, which the specification itself recommends.

## Practise

<details><summary>How does MCP differ from function calling?</summary>
Function calling is how a model asks for a tool. MCP is how an application discovers and reaches tools provided by separate programs.
</details>

## Key terms

* **MCP server:** a program exposing tools and data over the protocol.
