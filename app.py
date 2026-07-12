# כאן תדביק את כל קוד ה-Streamlit  המלא עם שתי השפות שנתתי לך בתשובה הקודמת
import streamlit as st
import pandas as pd
import plotly.express as px

# 1. הגדרות עמוד קבועות (חייב להישאר קבוע ללא תלות בשפה)
st.set_page_config(
    page_title="Eliyahu Zuzut - Portfolio",
    page_icon="📊",
    layout="wide"
)

# 2. ניהול שפה יציב באמצעות רכיב הבחירה הרשמי של סטרימליט
st.sidebar.markdown("# 🌐 Language / שפה")
lang_choice = st.sidebar.selectbox(
    "Choose Language / בחר שפה",
    options=["עברית", "English"],
    index=0
)
is_hebrew = (lang_choice == "עברית")
text_direction = "rtl" if is_hebrew else "ltr"
text_align = "right" if is_hebrew else "left"

# 3. הזרקת ה-CSS של ה-HTML שלך בצורה בטוחה ומבודדת
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Assistant:wght@300;400;600;700;800&display=swap');
    
    /* הגדרות גלובליות */
    .stApp {{
        background-color: #f8fafc !important;
        font-family: 'Assistant', sans-serif !important;
        color: #1e293b !important;
    }}
    
    /* תיבת קורות חיים מעוצבת בדיוק כמו ב-HTML שלך */
    .custom-card {{
        background-color: #ffffff !important;
        padding: 24px !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03) !important;
        border: 1px solid #f1f5f9 !important;
        margin-bottom: 20px !important;
        direction: {text_direction} !important;
        text-align: {text_align} !important;
    }}
    
    .card-title {{
        margin: 0 0 5px 0 !important;
        color: #1e3a8a !important;
        font-size: 20px !important;
        font-weight: 700 !important;
    }}
    
    .card-subtitle {{
        color: #475569 !important;
        font-weight: 600 !important;
        font-size: 15px !important;
        margin-bottom: 12px !important;
    }}
    
    .card-text {{
        margin-bottom: 8px !important;
        line-height: 1.6 !important;
        color: #334155 !important;
    }}
</style>
""", unsafe_allow_html=True)

# 4. פרטי קשר קבועים בסיידבר
st.sidebar.markdown("---")
st.sidebar.markdown(f"### 👤 {'פרטי קשר' if is_hebrew else 'Contact Info'}")
st.sidebar.markdown("**Email:** [ez44402@gmail.com](mailto:ez44402@gmail.com)")
st.sidebar.markdown("**LinkedIn:** [Profile](https://www.linkedin.com/)")

# 5. הזרקת כותרות ראשיות בכיוון הנכון
if is_hebrew:
    st.markdown('<h1 style="text-align: right; color: #1e3a8a; font-weight: 800;">אליהו זוזוט</h1>', unsafe_allow_html=True)
    st.markdown('<h3 style="text-align: right; color: #3b82f6; font-weight: 500; margin-bottom: 25px;">דאטה אנליסט</h3>', unsafe_allow_html=True)
    
    st.markdown('<h3 style="text-align: right; color: #1e3a8a;">🎯 תקציר מקצועי</h3>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: right; line-height: 1.6;">דאטה אנליסט בעל ניסיון מעשי בעיבוד, ניתוח והנגשת נתונים בסביבות ארגוניות ומבצעיות מורכבות. רקע בפיתוח דוחות, אפיון מדדים ושיפור תהליכים באמצעות כלי BI ופתרונות מבוססי AI.</p>', unsafe_allow_html=True)
else:
    st.markdown('<h1 style="text-align: left; color: #1e3a8a; font-weight: 800;">Eliyahu Zuzut</h1>', unsafe_allow_html=True)
    st.markdown('<h3 style="text-align: left; color: #3b82f6; font-weight: 500; margin-bottom: 25px;">Data Analyst</h3>', unsafe_allow_html=True)
    
    st.markdown('<h3 style="text-align: left; color: #1e3a8a;">🎯 Professional Summary</h3>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: left; line-height: 1.6;">Data Analyst with hands-on experience in processing, analyzing, and visualizing data within complex organizational and operational environments. Experienced in developing reports, defining metrics, and optimizing workflows using BI tools and AI solutions.</p>', unsafe_allow_html=True)

st.markdown('---')

# חלוקה לטורים עבור ניסיון ודשבורד/כישורים
col1, col2 = st.columns([1.8, 1.2])

with col1:
    if is_hebrew:
        st.markdown('<h3 style="text-align: right; color: #1e3a8a; padding-bottom: 8px; border-bottom: 2px solid #e2e8f0;">💼 ניסיון תעסוקתי</h3>', unsafe_allow_html=True)
        
        # עיריית ירושלים
        st.markdown("""
        <div class="custom-card">
            <div class="card-title">דאטה אנליסט (שירות לאומי)</div>
            <div class="card-subtitle">עיריית ירושלים | צוות הדאטה העירוני</div>
            <div class="card-text">• חלק מצוות הדאטה העירוני אחראי על פיתוח ושדרוג של דוחות קיימים ודשבורדים דינמיים, תוך טיפול שוטף בתקלות ואפיון מדדים.</div>
            <div class="card-text">• ניהול בקשות והרשאות משתמשים בתחום ה BI לצוות באמצעות Monday.com.</div>
        </div>
        """, unsafe_allow_html=True)
        
        # שב"ס
        st.markdown("""
        <div class="custom-card">
            <div class="card-title">דאטה אנליסט (שירות לאומי)</div>
            <div class="custom-card-subtitle" style="color: #475569; font-weight: 600; font-size: 15px; margin-bottom: 12px;">אגף המודיעין, שירות בתי הסוהר | צוות הקמת מרכז הדאטה</div>
            <div class="card-text">• שותפות והשתלבות בצוות ההקמה של מרכז הדאטה המודיעיני ביחידה.</div>
            <div class="card-text">• עיבוד קבצי CSV גולמיים, אפיון מדדי סינון ואנומליות, ובניית דשבורד Power BI מבוסס לוגיקת SQL לניתוח מהיר ואיתור מטרות.</div>
            <div class="card-text">• הפקת דוחות נתונים לדרג המבצעי בצוות ולפיקוד הבכיר באגף, אשר תרמו להפחתת עומסים מהמפעילים בצוות ומעבר לניהול תוכניות איסוף מבוססות דאטה.</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<h3 style="text-align: right; color: #1e3a8a; padding-bottom: 8px; border-bottom: 2px solid #e2e8f0;">🎓 השכלה</h3>', unsafe_allow_html=True)
        st.markdown('<p style="text-align: right;">• סטודנט בבית הספר להייטק ו- AI של Google ואוניברסיטת רייכמן</p>', unsafe_allow_html=True)
        st.markdown('<p style="text-align: right;">• הכשרת תעודה (500 שעות) דאטה אנליסט המכללה למינהל מבית ההסתדרות</p>', unsafe_allow_html=True)

    else:
        st.markdown('<h3 style="text-align: left; color: #1e3a8a; padding-bottom: 8px; border-bottom: 2px solid #e2e8f0;">💼 Professional Experience</h3>', unsafe_allow_html=True)
        
        # Jerusalem Municipality
        st.markdown("""
        <div class="custom-card">
            <div class="card-title">Data Analyst (National Service)</div>
            <div class="card-subtitle">Jerusalem Municipality | Municipal Data Team</div>
            <div class="card-text">• Part of the municipal data team, Maintains report accuracy and resolves data issues while upgrading dynamic dashboards.</div>
            <div class="card-text">• Manage BI requests for the data team using Monday.com.</div>
        </div>
        """, unsafe_allow_html=True)
        
        # IPS
        st.markdown("""
        <div class="custom-card">
            <div class="custom-card-title" style="color:#1e3a8a; font-size:20px; font-weight:700;">Data Analyst (National Service)</div>
            <div class="card-subtitle">Intelligence Division, Israel Prison Service | Intelligence Data Center Establishment</div>
            <div class="card-text">• Part of the establishment of the unit's intelligence data center.</div>
            <div class="card-text">• Processed raw CSV files, defined filtering criteria to identify anomalies, and built a dashboard using Power BI based on SQL logic to quickly identify targets.</div>
            <div class="card-text">• Creating data reports for the operational level in the team and the senior command in the division while reducing the workload of field operators and enabling data-driven plans.</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<h3 style="text-align: left; color: #1e3a8a; padding-bottom: 8px; border-bottom: 2px solid #e2e8f0;">🎓 Education</h3>', unsafe_allow_html=True)
        st.markdown('<p style="text-align: left;">• Student at Google and Reichman AI Tech School</p>', unsafe_allow_html=True)
        st.markdown('<p style="text-align: left;">• Data Analyst Certificate (500 Hours) The Histadrut College of Management</p>', unsafe_allow_html=True)

with col2:
    # חלק ה-Dashboard הוויזואלי (הגרף האינטראקטיבי)
    if is_hebrew:
        st.markdown('<h3 style="text-align: right; color: #1e3a8a; padding-bottom: 8px; border-bottom: 2px solid #e2e8f0;">📊 דשבורד כישורים</h3>', unsafe_allow_html=True)
        skills = ["SQL", "Power BI", "Python", "Excel / Google Sheets"]
    else:
        st.markdown('<h3 style="text-align: left; color: #1e3a8a; padding-bottom: 8px; border-bottom: 2px solid #e2e8f0;">📊 Skills Dashboard</h3>', unsafe_allow_html=True)
        skills = ["SQL (BigQuery)", "Power BI (Power Query)", "Python (Pandas)", "Advanced Excel"]

    df_skills = pd.DataFrame({
        "Skill": skills,
        "Level": [95, 90, 85, 90]
    })
    
    # יצירת גרף נקי ומותאם
    fig = px.bar(
        df_skills, 
        x="Level", 
        y="Skill", 
        orientation='h',
        text="Level",
        color="Level",
        color_continuous_scale=["#3b82f6", "#1e3a8a"]
    )
    
    fig.update_layout(
        showlegend=False, 
        height=240, 
        margin=dict(l=10, r=10, t=10, b=10),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        yaxis={'side': 'right' if is_hebrew else 'left', 'title': ''},
        xaxis={'title': '', 'visible': False}
    )
    fig.update_coloraxes(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    # מיומנויות מקצועיות
    if is_hebrew:
        st.markdown('<h3 style="text-align: right; color: #1e3a8a;">🧠 מיומנויות מקצועיות</h3>', unsafe_allow_html=True)
        st.markdown(
            "<div style='text-align: right; line-height: 1.6; font-size:15px;'>"
            "<strong>פרודוקטיביות ופיתוח מבוסס AI:</strong> ייעול קוד, אוטומציה של משימות וחקר נתונים באמצעות כלי AI.<br><br>"
            "<strong>ניתוח עסקי ואסטרטגיה:</strong> הבנה עסקית, אפיון מדדי ביצוע (KPIs) ומודלים אסטרטגיים.<br><br>"
            "<strong>Data Storytelling:</strong> תרגום נתונים ומדדים מורכבים לנרטיב עסקי בהיר ומצגות מניעות לפעולה עבור דרגי ניהול ובכירים."
            "</div>", unsafe_allow_html=True
        )
    else:
        st.markdown('<h3 style="text-align: left; color: #1e3a8a;">🧠 Professional Skills</h3>', unsafe_allow_html=True)
        st.markdown(
            "<div style='text-align: left; line-height: 1.6; font-size:15px;'>"
            "<strong>AI-Driven Productivity:</strong> Code optimization, task automation, research using AI tools Agentic AI by Gemini / Google Antigravity.<br><br>"
            "<strong>Business Analysis & Strategy:</strong> Business understanding, KPI definition, and strategic modeling (Game Theory) to translate data into actionable insights.<br><br>"
            "<strong>Data Storytelling & Analytics:</strong> Strong presentation skills for delivering complex findings clearly to stakeholders."
            "</div>", unsafe_allow_html=True
        )
