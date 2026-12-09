import streamlit as st
import pandas as pd
import re

from database import (
    create_table,
    insert_ticket,
    get_all_tickets,
    update_ticket_status,
    delete_ticket
)

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Smart IT Help Desk",
    page_icon="🎫",
    layout="wide"
)

create_table()
# Agent login credentials (demo only)
AGENT_USERNAME = "agent"
AGENT_PASSWORD = "helpdesk123"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }

    .block-container {
        padding-top: 2rem;
    }

    .main-title {
        font-size: 32px;
        font-weight: 700;
        color: #1e293b;
    }

    .subtitle {
        color: #64748b;
        font-size: 15px;
    }

    .section-title {
        font-size: 23px;
        font-weight: 600;
        color: #1e293b;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 10px;
        border: 1px solid #e2e8f0;
    }

    div.stButton > button {
        border-radius: 8px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

st.sidebar.title("🎫 Smart Help Desk")
st.sidebar.caption("IT Support Management System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Submit a Ticket",
        "Agent Dashboard",
        "Knowledge Base"
    ]
)

st.sidebar.divider()
st.sidebar.divider()

if not st.session_state.logged_in:

    st.sidebar.subheader("Agent Login")

    with st.sidebar.form("agent_login_form"):

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        login_button = st.form_submit_button("Login")

        if login_button:

            if username == AGENT_USERNAME and password == AGENT_PASSWORD:

                st.session_state.logged_in = True
                st.sidebar.success("Login successful!")
                st.rerun()

            else:
                st.sidebar.error("Invalid username or password.")

else:

    st.sidebar.success("Agent Logged In")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()


# ====================================================
# PAGE 1: SUBMIT A TICKET
# ====================================================

if page == "Submit a Ticket":

    st.markdown('<p class="main-title">Submit a Support Ticket</p>',
                unsafe_allow_html=True)

    st.markdown(
        '<p class="subtitle">Report your technical issue and our support team will assist you.</p>',
        unsafe_allow_html=True
    )

    st.divider()

    with st.form("ticket_form"):

        st.subheader("Customer Information")

        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Full Name")

        with col2:
            email = st.text_input("Email Address")

        st.subheader("Issue Details")

        col3, col4 = st.columns(2)

        with col3:
            category = st.selectbox(
                "Issue Category",
                [
                    "Network",
                    "Hardware",
                    "Software",
                    "Account",
                    "Other"
                ]
            )

        with col4:
            priority = st.selectbox(
                "Priority",
                ["Low", "Medium", "High", "Critical"]
            )

        description = st.text_area(
            "Describe Your Problem",
            placeholder="Explain the technical issue you are experiencing..."
        )

        submitted = st.form_submit_button(
            "Submit Ticket",
            use_container_width=True
        )

        if submitted:

            if not name.strip() or not email.strip() or not description.strip():

                st.error("Please fill in all required fields.")

            elif not re.match(
                r"^[\w\.-]+@[\w\.-]+\.\w+$",
                email.strip()
            ):

                st.error("Please enter a valid email address.")

            else:

                insert_ticket(
                    name.strip(),
                    email.strip(),
                    category,
                    priority,
                    description.strip()
                )

                st.success("Your support ticket has been submitted successfully!")
                st.rerun()


# ====================================================
# PAGE 2: AGENT DASHBOARD
# ====================================================

elif page == "Agent Dashboard":
    if not st.session_state.logged_in:
            st.warning("Please log in as an agent to access the dashboard.")
            st.stop()

    st.markdown('<p class="main-title">Agent Dashboard</p>',
                unsafe_allow_html=True)

    st.markdown(
        '<p class="subtitle">Monitor and manage customer support tickets.</p>',
        unsafe_allow_html=True
    )

    st.divider()

    tickets = get_all_tickets()

    columns = [
        "ID",
        "Name",
        "Email",
        "Category",
        "Priority",
        "Description",
        "Status"
    ]

    if tickets:

        df = pd.DataFrame(tickets, columns=columns)

        # ---------------- METRICS ----------------

        total = len(df)
        open_count = len(df[df["Status"] == "Open"])
        progress_count = len(df[df["Status"] == "In Progress"])
        resolved_count = len(df[df["Status"] == "Resolved"])

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Tickets", total)
        col2.metric("Open", open_count)
        col3.metric("In Progress", progress_count)
        col4.metric("Resolved", resolved_count)

        st.divider()

        # ---------------- FILTERS ----------------

        st.subheader("Ticket Management")

        filter_col1, filter_col2, filter_col3 = st.columns(3)

        with filter_col1:
            status_filter = st.selectbox(
                "Filter by Status",
                ["All", "Open", "In Progress", "Resolved"]
            )

        with filter_col2:
            priority_filter = st.selectbox(
                "Filter by Priority",
                ["All", "Low", "Medium", "High", "Critical"]
            )

        with filter_col3:
            search_query = st.text_input(
                "Search Tickets",
                placeholder="Search ID, name or email..."
            )

        filtered_df = df.copy()

        if status_filter != "All":
            filtered_df = filtered_df[
                filtered_df["Status"] == status_filter
            ]

        if priority_filter != "All":
            filtered_df = filtered_df[
                filtered_df["Priority"] == priority_filter
            ]

        if search_query.strip():

            query = search_query.strip()

            filtered_df = filtered_df[
                filtered_df["ID"].astype(str).str.contains(
                    query, case=False, regex=False
                )
                |
                filtered_df["Name"].str.contains(
                    query, case=False, na=False, regex=False
                )
                |
                filtered_df["Email"].str.contains(
                    query, case=False, na=False, regex=False
                )
            ]

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(f"Showing {len(filtered_df)} of {total} tickets.")

        st.divider()

        # ---------------- UPDATE STATUS ----------------

        st.subheader("Update Ticket Status")

        ticket_ids = df["ID"].tolist()

        selected_ticket = st.selectbox(
            "Select Ticket ID",
            ticket_ids,
            key="update_ticket"
        )

        new_status = st.selectbox(
            "Choose New Status",
            ["Open", "In Progress", "Resolved"],
            key="new_status"
        )

        if st.button("Update Status"):

            update_ticket_status(selected_ticket, new_status)

            st.success("Ticket status updated successfully!")
            st.rerun()

        st.divider()

        # ---------------- DELETE TICKET ----------------

        st.subheader("Delete a Ticket")

        delete_id = st.selectbox(
            "Select Ticket to Delete",
            ticket_ids,
            key="delete_ticket"
        )

        confirm_delete = st.checkbox(
            "I confirm that I want to permanently delete this ticket."
        )

        if st.button("Delete Ticket", type="secondary"):

            if confirm_delete:

                delete_ticket(delete_id)

                st.success("Ticket deleted successfully!")
                st.rerun()

            else:

                st.warning("Please confirm before deleting the ticket.")

    else:

        st.info("No tickets have been submitted yet.")


# ====================================================
# PAGE 3: KNOWLEDGE BASE
# ====================================================

elif page == "Knowledge Base":

    st.markdown('<p class="main-title">Knowledge Base</p>',
                unsafe_allow_html=True)

    st.markdown(
        '<p class="subtitle">Find common IT problems and their troubleshooting steps.</p>',
        unsafe_allow_html=True
    )

    st.divider()

    knowledge_base = {

        "Internet Not Working": [
            "Check whether Wi-Fi is enabled.",
            "Restart the Wi-Fi router.",
            "Check the network cable connection.",
            "Restart the computer.",
            "Contact the network administrator if the problem continues."
        ],

        "Computer Running Slowly": [
            "Close unnecessary applications.",
            "Check available storage space.",
            "Restart the computer.",
            "Disable unnecessary startup applications.",
            "Run an antivirus scan."
        ],

        "Printer Not Responding": [
            "Check whether the printer is powered on.",
            "Check the USB or Wi-Fi connection.",
            "Make sure paper is available.",
            "Check the printer queue.",
            "Restart the printer."
        ],

        "Software Installation Failure": [
            "Check available disk space.",
            "Verify system requirements.",
            "Run the installer as administrator.",
            "Download the installer again if necessary.",
            "Restart the computer and retry."
        ],

        "Login Problems": [
            "Check whether the username is correct.",
            "Verify the password.",
            "Check the Caps Lock key.",
            "Use the password reset option if needed.",
            "Contact the administrator if the account is locked."
        ]
    }

    selected_problem = st.selectbox(
        "Select a Common IT Problem",
        list(knowledge_base.keys())
    )

    st.subheader(selected_problem)

    st.write("Follow these troubleshooting steps:")

    for index, solution in enumerate(
        knowledge_base[selected_problem],
        start=1
    ):

        st.write(f"**{index}.** {solution}")

    st.divider()

    st.caption("Knowledge Base – Smart IT Help Desk")