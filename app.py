import chainlit as cl 
from main import agent 

@cl.on_chat_start 
async def start():
    """Initialize the chat session"""
    # Set a unique thread_id for this session
    thread_id = cl.user_session.get("id") 
    cl.user_session.set("config", {"configurable": {"thread_id":thread_id}})
    
    # Send welcome message
    await cl.Message(content="🤖 **ARK Agent Online**\n\nHow can I help you today?").send() 


@cl.on_message 
async def handle_message(message: cl.Message):
    """Handle incoming messages""" 
    config = cl.user_session.get("config")
    
    await cl.Message(content="**processing..........**").send()
    # Create a message placeholder for 
    # streaming (optional)
    msg = cl.Message(content="") 
    await msg.send()
    
    try:
        # Invoke the agent with just the 
        # current message The agent handles 
        # history via thread_id
        res = agent.invoke( {"messages": [("user", message.content)]}, config=config )
        
        # Extract response
        output = res["structured_response"].MainResponse
        
        # Update the message
        msg.content = output 
        await msg.update()
        
    except Exception as e: 
        msg.content = f"❌**Error**: {str(e)}"
        await msg.update()



if __name__ == "__main__":
    from chainlit.cli import run_chainlit
    run_chainlit(__file__)