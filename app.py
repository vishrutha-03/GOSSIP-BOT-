import streamlit as st
import google.generativeai as genai

# Configure the API key (replace with your actual key)
genai.configure(api_key="AIzaSyCfxCvI0HE5F1tSr3YuNlNM7CyHZYUpqLw")

# Initialize the model
model = genai.GenerativeModel('gemini-1.5-flash')

# Function to generate sassy gossip response for text
def generate_gossip_response_text(user_input):
    prompt = f"You are a sassy AI gossip bot who loves drama and juicy stories. Respond in a fun, sarcastic, and gossipy way to the following message: {user_input}"
    response = model.generate_content(prompt)
    return response.text

# Function to generate response for voice (transcribe and respond)
def generate_gossip_response_voice(audio_bytes):
    prompt = "Transcribe this audio message and then respond as a sassy AI gossip bot who loves drama and juicy stories, in a fun, sarcastic, and gossipy way to the transcribed message."
    response = model.generate_content([prompt, {"mime_type": "audio/wav", "data": audio_bytes}])
    return response.text

# Streamlit app
st.title("AI Gossip Bot")
st.write("Hey there, spill the tea! I'm your sassy gossip bot. Tell me something juicy, and I'll dish back with attitude.")

# Initialize chat history in session state
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Display chat history
st.subheader("Chat History")
for message in st.session_state.chat_history:
    st.write(message)

# Choose input type
input_type = st.selectbox("Choose input type:", ["Text", "Voice"])

user_input = ""
audio_input = None

if input_type == "Text":
    user_input = st.text_area("What's the gossip?", "", height=100)
elif input_type == "Voice":
    audio_input = st.audio_input("Record your gossip:")

if st.button("Spill It!"):
    if input_type == "Text" and user_input:
        # Add user message to history
        st.session_state.chat_history.append(f"**You:** {user_input}")
        # Generate bot response
        bot_response = generate_gossip_response_text(user_input)
        # Add bot response to history
        st.session_state.chat_history.append(f"**Gossip Bot:** {bot_response}")
        # Rerun to update display
        st.rerun()
    elif input_type == "Voice" and audio_input:
        # Add user message to history (placeholder)
        st.session_state.chat_history.append("**You:** [Voice message]")
        # Generate bot response
        bot_response = generate_gossip_response_voice(audio_input)
        # Add bot response to history
        st.session_state.chat_history.append(f"**Gossip Bot:** {bot_response}")
        # Rerun to update display
        st.rerun()
    else:
        st.write("Come on, give me some tea to spill!")
