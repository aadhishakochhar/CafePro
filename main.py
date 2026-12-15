
import sqlite3
import pandas as pd
import streamlit as st

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Brew & Bean | Cafe Management",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded"
)

DB_NAME = "cafe.db"

CATEGORIES = [
    "Coffee",
    "Tea",
    "Cold Beverages",
    "Snacks",
    "Desserts",
    "Other"
]


# ==========================================================
# DATABASE FUNCTIONS
# ==========================================================

def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS cafe_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                description TEXT
            )
        """)

        columns = [
            row[1]
            for row in conn.execute(
                "PRAGMA table_info(cafe_items)"
            ).fetchall()
        ]

        if "category" not in columns:
            conn.execute("""
                ALTER TABLE cafe_items
                ADD COLUMN category TEXT DEFAULT 'Other'
            """)


def fetch_all_items():
    with get_connection() as conn:
        return pd.read_sql_query(
            "SELECT * FROM cafe_items ORDER BY id DESC",
            conn
        )



def add_item(name, price, description, category):
    try:
        with get_connection() as conn:
            conn.execute("""
                INSERT INTO cafe_items
                (name, price, description, category)
                VALUES (?, ?, ?, ?)
            """, (name, price, description, category))

        return True

    except sqlite3.IntegrityError:
        return False


def update_item(item_id, name, price, description, category):
    with get_connection() as conn:
        conn.execute("""
            UPDATE cafe_items
            SET name = ?, price = ?, description = ?, category = ?
            WHERE id = ?
        """, (name, price, description, category, item_id))


def delete_item(item_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM cafe_items WHERE id = ?",
            (item_id,)
        )


initialize_database()


# ==========================================================
# CUSTOM CSS / DESIGN
# ==========================================================


st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #F7F3ED;
    color: #35251D;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #34241E;
}

[data-testid="stSidebar"] * {
    color: #F7F0E8 !important;
}

/* Main headings */
h1, h2, h3 {
    color: #493226 !important;
}

/* ALL FORM LABELS */
[data-testid="stWidgetLabel"] p,
.stTextInput label,
.stNumberInput label,
.stTextArea label,
.stSelectbox label,
.stCheckbox label {
    color: #76513B !important;
    font-weight: 600 !important;
}

/* Text input fields */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #35251D !important;
    border: 1px solid #D8C7B8 !important;
    border-radius: 9px !important;
}

/* Input placeholders */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #A18D7D !important;
    opacity: 1 !important;
}

/* Select boxes */
.stSelectbox [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border-color: #D8C7B8 !important;
    color: #35251D !important;
}

.stSelectbox [data-baseweb="select"] * {
    color: #35251D !important;
}

/* Dropdown options */
[data-baseweb="popover"],
[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
}

[role="option"] {
    color: #35251D !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E8DED2 !important;
    padding: 22px !important;
    border-radius: 14px !important;
    box-shadow: 0 2px 8px rgba(53,37,29,0.05);
}

[data-testid="stMetricLabel"] p {
    color: #76513B !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #35251D !important;
    font-weight: 700 !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background-color: #76513B !important;
    color: #FFFFFF !important;
    border: 1px solid #76513B !important;
    border-radius: 10px !important;
    padding: 10px 22px !important;
    font-weight: 600 !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #523727 !important;
    color: #FFFFFF !important;
    border-color: #523727 !important;
}

/* Forms */
div[data-testid="stForm"] {
    background-color: #FFFFFF !important;
    padding: 22px !important;
    border-radius: 12px !important;
    border: 1px solid #E8DED2 !important;
}

/* Dividers */
hr {
    border-color: #E8DED2;
}

/* Captions */
.stCaption {
    color: #76513B !important;
}

/* Fix dropdown menus */
[data-baseweb="popover"],
[data-baseweb="popover"] > div,
[data-baseweb="menu"],
[role="listbox"] {
    background-color: #FFFFFF !important;
    color: #35251D !important;
}

/* Individual dropdown options */
[role="option"] {
    background-color: #FFFFFF !important;
    color: #493226 !important;
}

/* Dropdown option hover */
[role="option"]:hover {
    background-color: #EFE7DC !important;
    color: #35251D !important;
}

/* Selected dropdown option */
[aria-selected="true"] {
    background-color: #E8DED2 !important;
    color: #35251D !important;
}

/* Dropdown selection box */
.stSelectbox [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #35251D !important;
    border: 1px solid #D8C7B8 !important;
    border-radius: 9px !important;
}



</style>
""", unsafe_allow_html=True)


# ==========================================================
# SIDEBAR NAVIGATION
# ==========================================================

with st.sidebar:

    st.markdown("# ☕ Brew & Bean")
    st.caption("CAFE MANAGEMENT SYSTEM")

    st.divider()

    pages = [
        "Dashboard",
        "Menu Management",
        "Add Menu Item",
        "Update Menu Item",
        "Delete Menu Item",
        "Analytics"
    ]

    if "navigation" not in st.session_state:
        st.session_state.navigation = "Dashboard"

    page = st.radio(
        "NAVIGATION",
        pages,
        key="navigation"
    )

    st.divider()

    st.markdown("### About")
    st.caption("Manage your cafe menu, products and pricing.")

    st.divider()
    st.caption("Powered by Python + SQLite")


# ==========================================================
# LOAD DATABASE RECORDS
# ==========================================================

df = fetch_all_items()

# Handle empty or older database records safely
if not df.empty:
    df["category"] = df["category"].fillna("Other")
    df["description"] = df["description"].fillna("")


# ==========================================================
# DASHBOARD
# ==========================================================

if page == "Dashboard":

    st.title("Good day! ☕")
    st.write("Welcome to your Cafe Management Dashboard.")

    st.divider()

    total_items = len(df)

    average_price = (
        df["price"].mean() if total_items else 0
    )

    highest_price = (
        df["price"].max() if total_items else 0
    )

    total_categories = (
        df["category"].nunique() if total_items else 0
    )

    # Dashboard metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Menu Items",
        total_items
    )

    col2.metric(
        "Average Price",
        f"₹{average_price:,.2f}"
    )

    col3.metric(
        "Highest Price",
        f"₹{highest_price:,.2f}"
    )

    col4.metric(
        "Categories",
        total_categories
    )

    st.divider()

    left, right = st.columns([2, 1])

    with left:

        st.subheader("Current Menu")

        if not df.empty:

            st.dataframe(
                df[["name", "category", "price", "description"]],
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("Your menu is currently empty.")

    with right:

        st.subheader("Quick Actions")


        def go_to_page(page_name):
            st.session_state.navigation = page_name


        st.button(
            "➕ Add New Item",
            use_container_width=True,
            on_click=go_to_page,
            args=("Add Menu Item",)
        )

        st.button(
            "📋 View Menu",
            use_container_width=True,
            on_click=go_to_page,
            args=("Menu Management",)
        )



# ==========================================================
# MENU MANAGEMENT
# ==========================================================

elif page == "Menu Management":

    st.title("Menu Management")
    st.write("View, search and filter your cafe menu.")

    if df.empty:

        st.info("No menu items found. Add your first item!")

    else:

        search = st.text_input(
            "🔍 Search Menu",
            placeholder="Enter an item name..."
        )

        selected_category = st.selectbox(
            "Filter by Category",
            ["All"] + sorted(df["category"].unique().tolist())
        )

        filtered_df = df.copy()

        if search:
            filtered_df = filtered_df[
                filtered_df["name"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        if selected_category != "All":
            filtered_df = filtered_df[
                filtered_df["category"] == selected_category
            ]

        st.caption(
            f"Showing {len(filtered_df)} menu item(s)"
        )

        st.dataframe(
            filtered_df[
                ["id", "name", "category", "price", "description"]
            ],
            use_container_width=True,
            hide_index=True
        )


# ==========================================================
# ADD MENU ITEM
# ==========================================================

elif page == "Add Menu Item":

    st.title("Add New Menu Item")
    st.write("Introduce a new product to your cafe menu.")

    with st.form("add_item_form"):

        name = st.text_input("Item Name")

        category = st.selectbox(
            "Category",
            CATEGORIES
        )

        price = st.number_input(
            "Price (₹)",
            min_value=0.01,
            value=100.0,
            step=5.0
        )

        description = st.text_area(
            "Description",
            placeholder="Describe your menu item..."
        )

        submitted = st.form_submit_button("Add Item")


        if submitted:

            if not name.strip():
                st.error("Please enter an item name.")

            else:
                success = add_item(
                    name.strip(),
                    price,
                    description.strip(),
                    category
                )

                if success:
                    st.success(f"{name} has been added successfully!")
                    st.rerun()
                else:
                    st.warning(
                        "This item already exists in this category!"
                    )


# ==========================================================
# UPDATE MENU ITEM
# ==========================================================

elif page == "Update Menu Item":

    st.title("Update Menu Item")
    st.write("Modify an existing menu item.")

    if df.empty:

        st.info("No items available to update.")

    else:

        selected_id = st.selectbox(
            "Select Menu Item",
            df["id"].tolist(),
            format_func=lambda x: (
                f"{df.loc[df['id'] == x, 'name'].iloc[0]} "
                f"(ID: {x})"
            )
        )

        item = df[df["id"] == selected_id].iloc[0]

        with st.form("update_item_form"):

            updated_name = st.text_input(
                "Item Name",
                value=item["name"]
            )

            old_category = item["category"]

            category_index = (
                CATEGORIES.index(old_category)
                if old_category in CATEGORIES
                else CATEGORIES.index("Other")
            )

            updated_category = st.selectbox(
                "Category",
                CATEGORIES,
                index=category_index
            )

            updated_price = st.number_input(
                "Price (₹)",
                min_value=0.01,
                value=max(float(item["price"]), 0.01),
                step=5.0
            )

            updated_description = st.text_area(
                "Description",
                value=item["description"]
            )

            submitted = st.form_submit_button("Save Changes")

            if submitted:

                if not updated_name.strip():

                    st.error("Item name cannot be empty.")

                else:

                    update_item(
                        selected_id,
                        updated_name.strip(),
                        updated_price,
                        updated_description.strip(),
                        updated_category
                    )

                    st.success("Item updated successfully!")

                    st.rerun()


# ==========================================================
# DELETE MENU ITEM
# ==========================================================

elif page == "Delete Menu Item":

    st.title("Delete Menu Item")
    st.write("Remove an item from your cafe menu.")

    if df.empty:

        st.info("No items available to delete.")

    else:

        selected_id = st.selectbox(
            "Select Item to Delete",
            df["id"].tolist(),
            format_func=lambda x: (
                f"{df.loc[df['id'] == x, 'name'].iloc[0]} "
                f"(ID: {x})"
            )
        )

        item = df[df["id"] == selected_id].iloc[0]

        st.warning(
            f"You are about to delete **{item['name']}** "
            f"priced at ₹{item['price']:.2f}."
        )

        confirm = st.checkbox(
            "I confirm that I want to delete this item."
        )

        if st.button(
            "Delete Item",
            disabled=not confirm
        ):

            delete_item(selected_id)

            st.success("Item deleted successfully!")

            st.rerun()


# ==========================================================
# ANALYTICS
# ==========================================================

elif page == "Analytics":

    st.title("Menu Analytics")
    st.write("Insights based on your actual cafe database.")

    if df.empty:

        st.info("Add menu items to generate analytics.")

    else:

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Items by Category")

            category_counts = (
                df["category"]
                .value_counts()
            )

            st.bar_chart(category_counts)

        with col2:

            st.subheader("Menu Price Comparison")

            st.bar_chart(
                df[["name", "price"]].set_index("name")
            )

        st.divider()

        st.subheader("Menu Summary")

        most_expensive = df.loc[df["price"].idxmax()]

        least_expensive = df.loc[df["price"].idxmin()]

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Most Expensive Item",
                most_expensive["name"],
                f"₹{most_expensive['price']:.2f}"
            )

        with col2:

            st.metric(
                "Least Expensive Item",
                least_expensive["name"],
                f"₹{least_expensive['price']:.2f}"
            )

        st.write(
            f"**Average Menu Price:** "
            f"₹{df['price'].mean():.2f}"
        )

        st.write(
            f"**Total Menu Items:** {len(df)}"
        )
