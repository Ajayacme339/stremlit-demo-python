import streamlit as st

# App Title
st.title("Ajay CoffeeShop Roasters")

# Sidebar Navigation
st.sidebar.title("Navigation")
page = st.sidebar.selectbox(
    "Choose a section",
    ["About Us", "FAQs", "Submit Feedback"],
    key="page_select"
)

# ---------------- ABOUT US -----------------
def about_us():
    st.header('About Us')
    col1, col2, col3 = st.columns(3)

    col1.header('Elizabeth Bennet')
    col1.write('Founder and CEO. Passionate about flavorful coffee.')
    col1.image("https://s3.amazonaws.com/dq-content/901/Elizabeth_Bennet.png")

    col2.header('Charles Bingley')
    col2.write('Marketing Director and Social Media Expert.')
    col2.image("https://s3.amazonaws.com/dq-content/901/Charles_Bingley.png")

    col3.header('Georgiana Darcy')
    col3.write('Creative genius behind the scenes!')
    col3.image("https://s3.amazonaws.com/dq-content/901/Georgiana_Darcy.png")


# ---------------- FAQs PAGE -----------------
def general_faqs():
    st.header('FAQs')
    bean_source_expander = st.expander('Where do you source your coffee beans?')
    with bean_source_expander:
        st.write('Our coffee beans are ethically sourced from family-owned farms and cooperatives across various coffee-growing regions, ensuring quality and sustainability in every cup.')
        
    roast_expander = st.expander('How do you roast your beans?')
    with roast_expander:
        st.write('We employ a combination of traditional and modern roasting techniques, meticulously adjusting the roast profile for each batch to bring out the unique flavors and aromas of the beans.')
        
    

# ---------------- FEEDBACK PAGE -----------------
def customer_feedback():
    st.header('Submit Feedback')
    st.write("Your input helps us brew a better experience. Please share your thoughts!")

    # Like / Dislike Buttons
    yes_button_clicked = st.button("Yes! I enjoyed it", key="yes_btn")
    no_button_clicked = st.button("No! It could be better", key="no_btn")

    if yes_button_clicked:
        st.success("Glad you enjoyed it! ☕😊")

    if no_button_clicked:
        st.warning("Sorry to hear that. We'll work on improving! 🙏")

    # Rating
    coffee_rating = st.slider(
        "Rate our coffee (1–10):",
        1, 10, 5,
        key="rating_slider"
    )

    # Service Type
    service_type = st.selectbox(
        "Type of service you experienced:",
        ["In-store", "Online", "Phone"],
        key="service_select"
    )

    st.write(f"You rated us **{coffee_rating}/10**, and experienced **{service_type}** service.")

    # Feedback Form
    name = st.text_input("Your Name:", key="name_input")
    message = st.text_area("Your Feedback:", key="msg_box")

    if message:
        st.write(f"### Thank you {name}!")
        st.write(f"Your feedback: *{message}*")


# ---------------- PAGE ROUTING -----------------
if page == "About Us":
    about_us()

elif page == "FAQs":
    general_faqs()

elif page == "Submit Feedback":
    customer_feedback()
