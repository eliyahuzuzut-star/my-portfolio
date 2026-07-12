# כאן תדביק את כל קוד ה-Streamlit המלא עם שתי השפות שנתתי לך בתשובה הקודמת
import streamlit as st
import pandas as pd
import plotly.express as px

# 1. הגדרות עמוד בסיסיות
st.set_page_config(
    page_title="Eliyahu Zuzut - Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. ניהול מצב השפה (Session State)
if 'language' not in st.session_state:
    st.session_state.language = 'Hebrew'  # שפת ברירת המחדל

# פונקציה לשינוי השפה בלחיצה על הכפתור
def toggle_language():
    if st.session_state.language == 'Hebrew':
        st.session_state.language = 'English'
    else:
        st.session_state.language = 'Hebrew'

# 3. הגדרת סרגל הצד (Sidebar) עם כפתור התרגום המדויק
st.sidebar.markdown("# 🌐 Language / שפה")
button_label = "Switch to English 🇬🇧" if st.session_state.language == 'Hebrew' else "עבור לעברית 🇮🇱"
st.sidebar.button(button_label, on_click=toggle_language)

st.sidebar.markdown("---")

is_hebrew = st.session_state.language == 'Hebrew'
text_direction = "rtl" if is_hebrew else "ltr"
text_align = "right" if is_hebrew else "left"

# 4. עיצוב CSS מלא המבוסס על קובצי ה-HTML שלך (פונט Assistant, רקע בהיר, כרטיסים לבנים עם צל עדין)
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Assistant:wght@300;400;600;700;800&display=swap');
    
    .stApp {{
        background-color: #f8fafc;
        font-family: 'Assistant', sans-serif;
        color: #1e293b;
        direction: {text_direction};
        text-align: {text_align};
    }}
    
    .main-title {{ 
        font-size: 44px; 
        font-weight: 800; 
        color: #1e3a8a; 
        margin-bottom: 5px;
        letter-spacing: -0.5px;
    }}
    .subtitle {{ 
        font-size: 22px; 
        color: #3b82f6; 
        font-weight: 500;
        margin-bottom: 25px; 
    }}
    .section-header {{ 
        font-size: 24px; 
        font-weight: 700; 
        color: #1e3a8a; 
        margin-top: 20px; 
        margin-bottom: 15px;
        padding-bottom: 8px; 
        border-bottom: 2px solid #e2e8f0;
    }}
    
    .experience-card {{
        background-color: #ffffff;
        padding: 24px;
        border-radius: 12px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
        border: 1px solid #f1f5f9;
        margin-bottom: 20px;
        direction: {text_direction};
        text-align: {text_align};
    }}
    
    .company-tag {{
        color: #475569;
        font-weight: 600;
        font-size: 15px;
        margin-bottom: 10px;
    }}
    .bullet-point {{
        margin-bottom: 8px;
        line-height: 1.6;
        color: #334155;
    }}
</style>
""", unsafe_allow_html=True)

# 5. ריכוז התוכן - העתקה מדויקת מילה במילה מקובצי קורות החיים שלך (ללא שום תרגום חופשי)
content = {
    'Hebrew': {
        'role': "דאטה אנליסט",
        'summary_title': "🎯 תקציר מקצועי",
        'summary_text': "דאטה אנליסט בעל ניסיון מעשי בעיבוד, ניתוח והנגשת נתונים בסביבות ארגוניות ומבצעיות מורכבות. רקע בפיתוח דוחות, אפיון מדדים ושיפור תהליכים באמצעות כלי BI ופתרונות מבוססי AI.",
        'exp_title': "💼 ניסיון תעסוקתי",
        'edu_title': "🎓 השכלה",
        'skills_title': "🛠️ כישורים טכנולוגיים",
        'prof_skills_title': "🧠 מיומנויות מקצועיות",
        'jlm_title': "דאטה אנליסט (שירות לאומי)",
        'jlm_company': "עיריית ירושלים",
        'jlm_p1': "• חלק מצוות הדאטה העירוני אחראי על פיתוח ושדרוג של דוחות קיימים ודשבורדים דינמיים, תוך טיפול שוטף בתקלות ואפיון מדדים.",
        'jlm_p2': "• ניהול בקשות והרשאות משתמשים בתחום ה BI לצוות באמצעות Monday.com.",
        'ips_title': "דאטה אנליסט (שירות לאומי)",
        'ips_company': "אגף המודיעין, שירות בתי הסוהר",
        'ips_p1': "• שותפות והשתלבות בצוות ההקמה של מרכז הדאטה המודיעיני ביחידה.",
        'ips_p2': "• עיבוד קבצי CSV גולמיים, אפיון מדדי סינון ואנומליות, ובניית דשבורד Power BI מבוסס לוגיקת SQL לניתוח מהיר ואיתור מטרות.",
        'ips_p3': "• הפקת דוחות נתונים לדרג המבצעי בצוות ולפיקוד הבכיר באגף , אשר תרמו להפחתת עומסים מהמפעילים בצוות ומעבר לניהול תוכניות איסוף מבוססות דאטה.",
        'edu_1': "• סטודנט בבית הספר להייטק ו- AI של Google ואוניברסיטת רייכמן",
        'edu_2': "• הכשרת תעודה (500 שעות) דאטה אנליסט המכללה למינהל מבית ההסתדרות"
    },
    'English': {
        'role': "Data Analyst",
        'summary_title': "🎯 Professional Summary",
        'summary_text': "Data Analyst with hands-on experience in processing, analyzing, and visualizing data within complex organizational and operational environments. Experienced in developing reports, defining metrics, and optimizing workflows using BI tools and AI solutions.",
        'exp_title': "💼 Professional Experience",
        'edu_title': "🎓 Education",
        'skills_title': "🛠️ Technical Skills",
        'prof_skills_title': "🧠 Professional Skills",
        'jlm_title': "Data Analyst (National Service)",
        'jlm_company': "Jerusalem Municipality",
        'jlm_p1': "• Part of the municipal data team , Maintains report accuracy and resolves data issueswhile upgrading dynamic dashboards.",
        'jlm_p2': "• Manage BI requests for the data team using Monday.com.",
        'ips_title': "Data Analyst (National Service)",
        'ips_company': "Intelligence Division, Israel Prison Service",
        'ips_p1': "• Part of the establishment of the unit's intelligence data center.",
        'ips_p2': "• Processed raw CSV files, defined filtering criteria to identify anomalies, and built a dashboard using Power BI based on SQL logic to quickly identify targets.",
        'ips_p3': "• Creating data reports for the operational level in the team and the senior command in the division while reducing the workload of field operators and enabling data-driven plans." ,
        'edu_1': "• Student at Google and Reichman AI Tech School",
        'edu_2': "• Data Analyst Certificate (500 Hours) The Histadrut College of Management"
    }
}

lang = st.session_state.language
data = content[lang]

# סרגל צד לפרטי קשר
st.sidebar.markdown(f"### 👤 {'פרטי קשר' if is_hebrew else 'Contact Info'}")
st.sidebar.markdown("**Email:** [ez44402@gmail.com](mailto:ez44402@gmail.com)")
st.sidebar.markdown("**LinkedIn:** [Profile](https://www.linkedin.com/)")

# כותרת ראשית ותקציר
st.markdown('<div class="main-title">Eliyahu Zuzut</div>', unsafe_allow_html=True)
st.markdown(f'<div class="subtitle">{data["role"]}</div>', unsafe_allow_html=True)

st.markdown(f"### {data['summary_title']}")
st.write(data['summary_text'])

st.markdown('---')

# חלוקה לטורים
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown(f'<div class="section-header">{data["exp_title"]}</div>', unsafe_allow_html=True)
    
    # כרטיס עיריית ירושלים
    st.markdown(f"""
    <div class="experience-card">
        <h4 style="margin:0; color:#1e3a8a;">{data['jlm_title']}</h4>
        <div class="company-tag">{data['jlm_company']}</div>
        <div class="bullet-point">{data['jlm_p1']}</div>
        <div class="bullet-point">{data['jlm_p2']}</div>
    </div>
    """, unsafe_allow_html=True)
    
    # כרטיס שב"ס
    st.markdown(f"""
    <div class="experience-card">
        <h4 style="margin:0; color:#1e3a8a;">{data['ips_title']}</h4>
        <div class="company-tag">{data['ips_company']}</div>
        <div class="bullet-point">{data['ips_p1']}</div>
        <div class="bullet-point">{data['ips_p2']}</div>
        <div class="bullet-point">{data['ips_p3']}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f'<div class="section-header">{data["edu_title"]}</div>', unsafe_allow_html=True)
    st.markdown(data['edu_1'])
    st.markdown(data['edu_2'])

with col2:
    # 6. הצגת חלק הניתוח והכישורים הטכנולוגיים המדויקים מתוך שני הקבצים
    st.markdown(f'<div class="section-header">{data["skills_title"]}</div>', unsafe_allow_html=True)
    
    # מיפוי כישורים נפרד לכל שפה מתוך קורות החיים המתאימים
    skills_map = {
        'Hebrew': ["SQL", "Power BI", "Python", "Excel / Google Sheets"],
        'English': ["SQL (BigQuery)", "Power BI (Power Query)", "Python (Pandas, NumPy)", "Advanced Excel / G-Sheets"]
    }
    
    skills_data = {
        "Skill": skills_map[lang],
        "Confidence Level": [95, 90, 85, 90]
    }
    df_skills = pd.DataFrame(skills_data)
    
    fig = px.bar(
        df_skills, 
        x="Confidence Level", 
        y="Skill", 
        orientation='h',
        text="Confidence Level",
        color="Confidence Level",
        color_continuous_scale=["#3b82f6", "#1e3a8a"]
    )
    fig.update_layout(
        showlegend=False, 
        height=260, 
        margin=dict(l=10, r=10, t=10, b=10),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        yaxis={'side': 'right' if is_hebrew else 'left', 'title': ''},
        xaxis={'title': ''}
    )
    fig.update_coloraxes(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    # מיומנויות מקצועיות - מועתק מילה במילה
    st.markdown(f"### {data['prof_skills_title']}")
    if is_hebrew:
        st.markdown(
            "**פרודוקטיביות ופיתוח מבוסס AI:** ייעול קוד, אוטומציה של משימות וחקר נתונים באמצעות כלי AI.\n\n"
            "**ניתוח עסקי ואסטרטגיה:** הבנה עסקית, אפיון מדדי ביצוע (KPIs) ומודלים אסטרטגיים.\n\n"
            "**Data Storytelling:** תרגום נתונים ומדדים מורכבים לנרטיב עסקי בהיר ומצגות מניעות לפעולה עבור דרגי ניהול ובכירים."
        )
    else:
        st.markdown(
            "**AI-Driven Productivity:** code optimization, task automation, research using AI tools Agentic AI by Gemini / Google Antigravity .\n\n"
            "**Business Analysis & Strategy:** Business understanding, KPI definition, and strategic modeling (Game Theory) to translate data into actionable insights.\n\n"
            "**Data Storytelling & Analytics:** Strong presentation skills for delivering complex findings clearly to stakeholders."
        )
