import streamlit as st

st.set_page_config(
    page_title="Rasoul Jafari",
    page_icon="C:\\Users\\parsiana\\Desktop\\personal website\\logos\\my logo.png",
    layout="wide",
    initial_sidebar_state="expanded",  # locked, collapsed, expanded
)

st.sidebar.title("Sidebar Menu")
st.sidebar.markdown("---")
page = st.sidebar.radio(
    "Go to",
    ["Home Page", "About Me", "Skills", "Work Experience", "Contact Me"],
    label_visibility="collapsed",  # visible (default), hidden, collapsed
)

st.sidebar.markdown("---")
st.sidebar.caption("Built with Streamlit")
st.sidebar.caption("©️ 2026")

if page == "Home Page":
    st.title("👏 Welcome to my Personal Website!")
    st.markdown(
        """
        # Nice to meet you.
        """
    )
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown(
            """
            Hi, my name is **Rasoul Jafari**
            I am an AI Engineer/Python Instructor/AI Instructor who loves building new things.

            This is my little corner of internet where you can learn about me, my skills and the work I've done!

            Feel free to explore different sections in sidebar!

            """
        )
        st.markdown("---")
        st.subheader("Quick Highlight")
        metric_col1, metric_col2, metric_col3 = st.columns(3)
        with metric_col1:
            st.metric(label="Years of Experience", value="5+")
        with metric_col2:
            st.metric(label="Projects Completed", value="30+")
        with metric_col3:
            st.metric(label="Happy Clients!", value="20+")

    with col2:
        st.info("📌 Use sidebar to navigate my personal website!")
        st.success("💡 Tip: You can use `Contact Me` web page to send an email")

elif page == "About Me":
    st.title("🙋‍♂️ About Me")
    st.markdown("---")

    about_col1, about_col2 = st.columns([2, 1])
    with about_col1:
        st.subheader("Who I Am")
        st.write(
            """
            I am **Rasoul Jafari**, an AI Engineer, Python Instructor, and AI Instructor focused on
            turning complex machine learning and software concepts into practical tools and clear
            learning experiences.
            """
        )
        st.write(
            """
            Whether I am architecting LLM/AI workflows, writing clean Python applications, or
            mentoring students and teams, I enjoy breaking down difficult ideas into hands-on projects.
            """
        )

    with about_col2:
        st.subheader("At a Glance")
        st.markdown(
            """
            - **Role:** AI Engineer & Instructor
            - **Focus:** Applied AI, Python, Teaching
            - **Approach:** Practical, hands-on, iterative
            """
        )

elif page == "Skills":
    st.title("🛠️ Skills")
    st.markdown("---")

    skill_col1, skill_col2, skill_col3 = st.columns(3)

    with skill_col1:
        st.subheader("Programming & Data")
        st.markdown(
            """
            - **Python** (OOP, scripting, data pipelines)
            - **SQL & Databases**
            - **NumPy, Pandas, Data Visualization**
            - **Git & Version Control**
            """
        )

    with skill_col2:
        st.subheader("AI & Machine Learning")
        st.markdown(
            """
            - **Machine Learning & Deep Learning**
            - **LLMs, RAG & Prompt Engineering**
            - **Model Evaluation & Deployment**
            - **Streamlit & API Integration**
            """
        )

    with skill_col3:
        st.subheader("Teaching & Communication")
        st.markdown(
            """
            - **Curriculum & Lab Design**
            - **Live Coding & Workshops**
            - **Technical Documentation**
            - **1-on-1 Mentorship**
            """
        )

elif page == "Work Experience":
    st.title("💼 Work Experience")
    st.markdown("---")

    with st.expander("AI Engineer", expanded=True):
        st.caption("Recent / Current")
        st.markdown(
            """
            - Designed and built AI-powered applications and automation workflows.
            - Integrated data processing pipelines with machine learning and LLM components.
            - Collaborated with clients and stakeholders to deliver reliable, maintainable solutions.
            """
        )

    with st.expander("Python & AI Instructor"):
        st.caption("Teaching & Training")
        st.markdown(
            """
            - Taught Python programming and applied AI concepts through structured lessons and projects.
            - Guided learners from fundamentals to building real-world applications.
            - Created exercises, code walkthroughs, and practical assessments.
            """
        )

    with st.expander("Freelance & Consulting Projects"):
        st.caption("30+ Projects Completed")
        st.markdown(
            """
            - Delivered custom Python tools, prototypes, and data/AI solutions for diverse clients.
            - Focused on clear communication, fast iteration, and clean code structure.
            """
        )

elif page == "Contact Me":
    st.title("✉️ Contact Me")
    st.markdown("Have a project idea, training request, or question? Send a message below.")
    st.markdown("---")

    contact_col1, contact_col2 = st.columns([2, 1])

    with contact_col1:
        with st.form("contact_form", clear_on_submit=True):
            name = st.text_input("Your Name", placeholder="Jane Doe")
            email = st.text_input("Your Email", placeholder="jane@example.com")
            subject = st.text_input("Subject", placeholder="AI Project / Training Inquiry")
            message = st.text_area("Message", height=150, placeholder="Write your message here...")
            submitted = st.form_submit_button("Send Message")

            if submitted:
                if not name.strip() or not email.strip() or not message.strip():
                    st.error("Please fill in your name, email, and message.")
                elif "@" not in email or "." not in email.split("@")[-1]:
                    st.warning("Please enter a valid email address.")
                else:
                    # Connect smtplib, Resend, SendGrid, or Formspree here to send real emails
                    st.success(f"Thanks, {name}! Your message has been prepared.")

    with contact_col2:
        st.subheader("Direct Links")
        st.markdown(
            """
            - **Email:** `your-email@example.com`
            - **GitHub:** `https://github.com/your-username`
            - **LinkedIn:** `https://linkedin.com/in/your-profile`
            """
        )
        st.info("Tip: Connect an email API or SMTP backend inside the form handler to receive submissions.")