import requests
import sseclient
import uuid

def stream_sse_from_server():
    session_id = str(uuid.uuid4())

    msgUrl = f"http://localhost:8000/server1/messages?session_id={session_id}"
    sseUrl = f"http://localhost:8000/server1/sse?session_id={session_id}"

    payload = {"msg": "What tools do you have access to?"}
    resp = requests.post(msgUrl, json=payload)
    #add resp code check here

    response = requests.get(sseUrl, stream=True)
    # add check code

    client = sseclient.SSEClient(response)
    for event in client.events():
        print(event.data)

stream_sse_from_server()


# import httpx

# async def get_mcp_tools():
#     async with httpx.AsyncClient() as client:
#         # Get tools from server1
#         response1 = await client.get("http://localhost:8000/server1/sse")
#         tools1 = response1.json()
        
#         # Get tools from server2
#         response2 = await client.get("http://localhost:8000/server2/sse")
#         tools2 = response2.json()
        
#         return {
#             "server1_tools": tools1["tools"],
#             "server2_tools": tools2["tools"]
#         }

# get_mcp_tools()