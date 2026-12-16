import streamlit as st
import pandas as pd

# 網頁設定
st.set_page_config(page_title="Student Learning Insight", page_icon="📘", layout="wide")

# 建立 12 筆模擬學生資料
data = {
    "name": [
        "小安",
        "小華",
        "小美",
        "小傑",
        "小琳",
        "小宇",
        "小晴",
        "小豪",
        "小君",
        "小恩",
        "小哲",
        "小涵",
    ],
    "class_name": [
        "101",
        "101",
        "101",
        "101",
        "102",
        "102",
        "102",
        "102",
        "101",
        "102",
        "101",
        "102",
    ],
    "Chinese": [85, 72, 91, 58, 77, 88, 69, 95, 62, 81, 74, 90],
    "English": [78, 55, 93, 66, 82, 71, 59, 88, 73, 96, 64, 84],
    "Math": [92, 48, 76, 65, 83, 57, 94, 72, 61, 89, 54, 80],
}

df = pd.DataFrame(data)

# App 標題
st.title("📘 Student Learning Insight")
st.caption("學生學習表現查詢原型｜教學用模擬資料")

# 側邊欄功能選單
page = st.sidebar.radio("功能選單", ["學習概況", "個別學生查詢", "使用說明"])

# ------------------------------
# 功能一：學習概況
# ------------------------------
if page == "學習概況":

    st.header("📊 學習概況")
    st.write("快速了解目前模擬資料的整體表現。")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("學生人數", len(df))

    with col2:
        st.metric("班級數", df["class_name"].nunique())

    with col3:
        st.metric("資料筆數", len(df))

    chinese_avg = df["Chinese"].mean()
    english_avg = df["English"].mean()
    math_avg = df["Math"].mean()

    st.subheader("各科平均分數")

    subject_average = pd.DataFrame(
        {
            "科目": ["國文", "英文", "數學"],
            "平均分數": [chinese_avg, english_avg, math_avg],
        }
    )

    st.bar_chart(subject_average, x="科目", y="平均分數")

    st.info("以上數據為教學用模擬資料。")

# ------------------------------
# 功能二：個別學生查詢
# ------------------------------
elif page == "個別學生查詢":

    st.header("🔍 個別學生查詢")
    st.write("選擇學生後，查看個別學習表現。")

    with st.form("student_search_form"):

        student_name = st.selectbox("請選擇學生", df["name"].tolist())

        submitted = st.form_submit_button("查詢學生")

    if submitted:

        result = df[df["name"] == student_name]

        if not result.empty:

            student = result.iloc[0]

            average = result[["Chinese", "English", "Math"]].mean()

            st.success("查詢完成！")

            st.subheader(f"{student_name} 的學習資料")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("班級", student["class_name"])

            with col2:
                st.metric("三科平均分數", round(average, 1))

            # 學習摘要
            if average >= 80:
                st.success("三科平均達 80 分以上")
            else:
                st.info("可進一步查看各科成績")

            score_result = pd.DataFrame(
                {
                    "科目": ["國文", "英文", "數學"],
                    "成績": [student["Chinese"], student["English"], student["Math"]],
                }
            )

            st.subheader("各科成績")

            st.bar_chart(score_result, x="科目", y="成績")

            st.subheader("成績明細表")
            st.dataframe(score_result, width="stretch")

        else:
            st.warning("找不到這位學生的資料。")

# ------------------------------
# 功能三：使用說明
# ------------------------------
else:

    st.header("📖 使用說明")

    st.subheader("App 功能介紹")

    st.markdown("""
    1. **學習概況**：查看整體學生人數與各科平均分數。
    2. **個別學生查詢**：選擇學生，查看個別成績。
    3. **使用說明**：了解本 App 的功能與資料來源。
    """)

    st.subheader("資料欄位")

    st.write("name：學生姓名")
    st.write("class_name：班級")
    st.write("Chinese：國文成績")
    st.write("English：英文成績")
    st.write("Math：數學成績")

    st.info("本作品使用 12 筆教學用模擬資料，並非真實學生資料。")

    st.subheader("操作方式")

    st.write("1. 從左側功能選單選擇功能。")
    st.write("2. 進入個別學生查詢。")
    st.write("3. 選擇學生姓名。")
    st.write("4. 按下查詢學生。")
    st.write("5. 查看查詢結果。")
