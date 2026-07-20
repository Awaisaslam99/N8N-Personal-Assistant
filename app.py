import streamlit as st
import requests

# create the title for the page
st.title("🤝 Your Personal AI Assistant")

# add subheader
st.subheader("What can your personal assistant do?")

# create a list of what your assistant can do
st.markdown("""
1. Answer questions on various topics.   
2. Arrange Calendar events and meetings.  
3. Read your emails and send replies, can even summarize them for you.
4. Manage your tasks and to-do lists.
5. Take quick notes for you.
6. Track your expenses and budgeting.
""")

# add chats subheader
st.subheader("💬 Chat with your assistant")

# create a session state for message history
if "messages" not in st.session_state:
    st.session_state.messages = []

# show the messages in chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# create a chat input box
user_message = st.chat_input("Type your message here...")
      
# if user sends a message
if user_message:
    with st.chat_message("user"):
        st.markdown(user_message)
        # append the user message to message history
        st.session_state.messages.append({"role": "user", "content": user_message})
    
    # Send the user message to the n8n webhook INSIDE the block
    try:
        response = requests.post(
            "http://localhost:5678/webhook/ee73e6b0-5f3f-46b9-86db-af2a44c12017",
            json={"message": user_message}
        )
        
        # Get the AI response from webhook
        # Safely extract output matching n8n's structure
        res_json = response.json()
        if isinstance(res_json, list) and len(res_json) > 0:
            ai_response = res_json[0].get("output", "No output returned from agent.")
        else:
            ai_response = res_json.get("output", "No output returned from agent.")
            
    except Exception as e:
        ai_response = f"❌ Error connecting to n8n webhook: {str(e)}"
    
    # display the AI response in chat
    with st.chat_message("assistant"):
        st.markdown(ai_response)
        # append the AI response to message history
        st.session_state.messages.append({"role": "assistant", "content": ai_response})