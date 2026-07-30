import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="EduPro Analytics",
    page_icon="🎓",
    layout="wide"
)

# ==========================================
# LOAD DATA
# ==========================================

file_path = "EduPro Online Platform (1).xlsx"

users = pd.read_excel(
    file_path,
    sheet_name="Users"
)

courses = pd.read_excel(
    file_path,
    sheet_name="Courses"
)

transactions = pd.read_excel(
    file_path,
    sheet_name="Transactions"
)

# ==========================================
# MERGE DATA
# ==========================================

df = transactions.merge(
    users,
    on="UserID",
    how="left"
)

df = df.merge(
    courses,
    on="CourseID",
    how="left"
)

# ==========================================
# CREATE AGE GROUP
# ==========================================

bins = [0, 17, 25, 35, 45, float("inf")]

labels = [
    "Under 18",
    "18-25",
    "26-35",
    "36-45",
    "46+"
]

df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=bins,
    labels=labels
)

# ==========================================
# TITLE
# ==========================================

st.title("🎓 EduPro Learner Analytics Dashboard")

st.markdown(
    """
    ### Learner Demographics and Course Enrollment Behavior Analysis
    """
)

st.divider()

# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.header("🔎 Dashboard Filters")

age_filter = st.sidebar.multiselect(
    "Age Group",
    options=df["AgeGroup"].dropna().unique(),
    default=list(df["AgeGroup"].dropna().unique())
)

gender_filter = st.sidebar.multiselect(
    "Gender",
    options=df["Gender"].dropna().unique(),
    default=list(df["Gender"].dropna().unique())
)

category_filter = st.sidebar.multiselect(
    "Course Category",
    options=df["CourseCategory"].dropna().unique(),
    default=list(df["CourseCategory"].dropna().unique())
)

level_filter = st.sidebar.multiselect(
    "Course Level",
    options=df["CourseLevel"].dropna().unique(),
    default=list(df["CourseLevel"].dropna().unique())
)

# ==========================================
# APPLY FILTERS
# ==========================================

filtered_df = df[
    df["AgeGroup"].isin(age_filter)
    & df["Gender"].isin(gender_filter)
    & df["CourseCategory"].isin(category_filter)
    & df["CourseLevel"].isin(level_filter)
]

# ==========================================
# KPIs
# ==========================================

total_enrollments = len(filtered_df)

total_learners = filtered_df["UserID"].nunique()

total_courses = filtered_df["CourseID"].nunique()

average_courses = (
    filtered_df.groupby("UserID")["CourseID"]
    .nunique()
    .mean()
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Enrollments",
    f"{total_enrollments:,}"
)

col2.metric(
    "Active Learners",
    f"{total_learners:,}"
)

col3.metric(
    "Courses",
    f"{total_courses:,}"
)

col4.metric(
    "Avg Courses/Learner",
    f"{average_courses:.2f}"
)

st.divider()

# ==========================================
# ROW 1 - AGE AND GENDER
# ==========================================

col1, col2 = st.columns(2)

with col1:

    age_data = (
        filtered_df.groupby(
            "AgeGroup",
            observed=False
        )["UserID"]
        .nunique()
        .reset_index(name="Learners")
    )

    fig = px.bar(
        age_data,
        x="AgeGroup",
        y="Learners",
        title="Learner Distribution by Age Group"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    gender_data = (
        filtered_df["Gender"]
        .value_counts()
        .reset_index()
    )

    gender_data.columns = [
        "Gender",
        "Enrollments"
    ]

    fig = px.pie(
        gender_data,
        names="Gender",
        values="Enrollments",
        title="Gender Participation"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================
# ROW 2 - COURSE ANALYSIS
# ==========================================

col1, col2 = st.columns(2)

with col1:

    category_data = (
        filtered_df["CourseCategory"]
        .value_counts()
        .reset_index()
    )

    category_data.columns = [
        "CourseCategory",
        "Enrollments"
    ]

    fig = px.bar(
        category_data,
        x="CourseCategory",
        y="Enrollments",
        title="Course Category Popularity"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    level_data = (
        filtered_df["CourseLevel"]
        .value_counts()
        .reset_index()
    )

    level_data.columns = [
        "CourseLevel",
        "Enrollments"
    ]

    fig = px.pie(
        level_data,
        names="CourseLevel",
        values="Enrollments",
        title="Course Level Preference"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================
# AGE × CATEGORY HEATMAP
# ==========================================

st.subheader("🔥 Age Group vs Course Category")

heatmap_data = pd.crosstab(
    filtered_df["AgeGroup"],
    filtered_df["CourseCategory"]
)

fig = px.imshow(
    heatmap_data,
    text_auto=True,
    aspect="auto",
    title="Enrollment Heatmap: Age Group × Course Category"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# GENDER × LEVEL
# ==========================================

st.subheader("👥 Gender vs Course Level")

gender_level = pd.crosstab(
    filtered_df["Gender"],
    filtered_df["CourseLevel"]
)

fig = px.bar(
    gender_level,
    barmode="group",
    title="Gender-Based Course Level Preference"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# RAW DATA
# ==========================================

st.subheader("📋 Detailed Enrollment Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)