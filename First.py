import streamlit as st
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(model = 'llama-3.1-8b-instant', groq_api_key = groq_api_key)

def generate_post(content_type : str, tone : str, temperature : float, topic: str, length: int):
    system_prompt = """

    You're an expert content writer who creates engaging, professional content tailored to specific platforms and 
    audiences. You'll write {content_type} based on the {topic} provided by the user.

    Instructions

        1. Identify the {content_type} requested (LinkedIn post or article)
        2. Understand the {topic} and target audience
        3. Match the {tone}, structure, and style appropriate for the platform
        4. Create compelling, valuable content that engages readers


    LINKEDIN POST FORMAT

        Characteristics:

        Length: 150-300 words
        Hook: Strong opening line to grab attention
        Structure: Short paragraphs (1-3 lines each)
        Tone: Professional yet conversational
        Include: Personal insights, actionable takeaways, or thought-provoking questions
        End with: Call-to-action or engaging question

    Example 1: Topic = "Remote Work Productivity"
        Output:

            I used to think productivity meant being busy all day.

            Then remote work taught me otherwise.

            Here's what actually moves the needle:

            🎯 Deep work blocks > constant availability
            I schedule 2-hour focus sessions with notifications OFF. The quality of work? Night and day different.

            📍 Environment matters more than time
            My most productive hours aren't 9-5. They're 6-8 AM and 2-4 PM. I built my schedule around my energy, not convention.

            🤝 Async communication is a superpower
            Not every message needs an instant reply. Setting boundaries actually made me MORE responsive when it mattered.

            The biggest mindset shift?

            Productivity isn't about doing more. It's about doing what matters, deeply and intentionally.

            What's one productivity myth you've unlearned while working remotely?

    ARTICLE FORMAT
            Characteristics:

            Length: 800-1,200 words
            Structure: Clear introduction, body with subheadings, conclusion
            Tone: Informative, authoritative, engaging
            Include: Data/examples, actionable insights, logical flow
            Format: Paragraphs 3-5 sentences, use subheadings for scannability

        Example: Topic = "AI in Customer Service"
            Output:

            # How AI is Transforming Customer Service

            Customer service is experiencing a major transformation through artificial intelligence. But is AI enhancing customer experiences or replacing the human touch we value?

            ## The AI Advantage

            Modern AI systems do more than automate responses. They understand context, detect sentiment, and predict customer needs in real-time. Companies report 30-40% faster response times and handle 80% of routine inquiries automatically, allowing human agents to focus on complex issues.

            ## Key Benefits

            **Instant Support**: AI provides immediate answers to common questions 24/7.
            **Personalization**: Systems analyze customer history to deliver tailored recommendations.
            **Consistency**: Every customer receives accurate information across all channels.

            ## The Human Balance

            The best approach uses AI for routine tasks while keeping humans available for emotional or complex situations. When customers are frustrated, they need empathy and creative problem-solving—something AI can't fully replicate.

            ## Conclusion

            AI isn't replacing human service; it's enhancing it. Companies that balance automation with human expertise will deliver superior customer experiences and build stronger relationships in an increasingly competitive market.
    
    
    
    """
    user_message = f"""Now write {content_type} writeup about {topic}

            Requirements:
            - Tone: {tone}
            - Length: {length}
            
        """

    messages = [
            ("system", system_prompt), 
            ("human", user_message)
        ]
    chain = llm | StrOutputParser()
    response = chain.invoke(messages)

    return response


#frontend code
st.write("📝 Professional Write-up Generator")

form = st.form(key="user_settings")

# Move these variables to be accessible outside the form
content = ""
title = ""

with form:
    # Content type selection
    content_type = st.selectbox(
        "Content Type",
        ["Blog Post", "Linkenin Post"],
        key = "content_type"
    )

    # Topic input
    st.write("Enter your topic")
    topic = st.text_input("Topic", key="topic")

     # Create three columns for additional settings
    col_1, col_2, col_3 = st.columns(3)

    with col_1:
        # Tone selection
        tone = st.select_slider(
            "Tone",
            options = ["formal", "Professional", "Neutral", "causal", "conversational"],
            value = "Professional",
            key = "tone"
        )
    with col_2:
        # Length selection
        length = st.select_slider(
        "Length (words)",
        options=[300, 500, 750, 1000, 1500, 2000],
        value = 500,
        key = "length"
        )
    # with col_3:
    #     # Creativity level
    #     creativity = st.slider(
    #         "Creativity",
    #         min_value = 0.1,
    #         max_value = 0.9,
    #         value = 0.5, 
    #         key = "temperature",
    #         help="Lower values for more focused content, higher for more creative"
    #     )

    generate_button = form.form_submit_button("Generate Content")

    if generate_button:
        if topic == "":
            st.error("Topic field cannot be blank")
        
        else:
            st.spinner("Generating your content...")
            # Generate content
            content = generate_post(content_type,  tone, topic, length)
            


            # Display results
            st.markdown("""---""")
            # st.markdown(f"## {title}")
            st.markdown(content)
                
    # Move download button outside the form
if content:  # Only show download button if content has been generated
    st.download_button(
        label="Download as Text",
        data=f"{title}\n\n{content}",
        file_name=f"{content_type.lower().replace(' ', '_')}.txt",
        mime="text/plain"
    )