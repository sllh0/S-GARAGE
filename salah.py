# -*- coding: utf-8 -*-
"""
S-GARAGE | Gaming Lounge Web App
=================================
تطبيق ويب متكامل لصالة الألعاب الإلكترونية "S-GARAGE"
مبني بالكامل بلغة Python باستخدام مكتبة Streamlit.

تشغيل التطبيق:
    streamlit run app.py
"""

import streamlit as st
import datetime

# ============================================================
#  1) إعدادات الصفحة العامة (Page Config)
# ============================================================
st.set_page_config(
    page_title="S-GARAGE | Gaming Lounge",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================
#  2) التصميم العام (Custom CSS - Dark Theme)
# ============================================================
# لوحة الألوان المطلوبة:
#   خلفية أساسية : #0f1115
#   كروت/حاويات  : #1a1d24
#   نص أساسي     : #ffffff
#   نص ثانوي     : #b3b8c2 (رمادي خفيف)
#   لون تفاعلي   : #4a90e2 (أزرق خفيف)
#   لون نجاح     : #2ecc71 (أخضر ناعم)

CUSTOM_CSS = """
<style>
    :root{
        --bg-main:#0f1115;
        --bg-card:#1a1d24;
        --text-main:#ffffff;
        --text-secondary:#b3b8c2;
        --accent-blue:#4a90e2;
        --accent-green:#2ecc71;
        --accent-red:#e74c3c;
        --border-soft:#2a2e38;
    }

    /* خلفية التطبيق بالكامل */
    .stApp{
        background-color:var(--bg-main);
        color:var(--text-main);
    }

    /* إخفاء العناصر الافتراضية غير المرغوبة */
    #MainMenu {visibility:hidden;}
    footer {visibility:hidden;}
    header[data-testid="stHeader"]{
        background-color:var(--bg-main);
    }

    /* اتجاه الصفحة من اليمين لليسار لدعم العربية */
    html, body, [class*="css"]{
        direction:rtl;
        font-family:'Segoe UI','Tahoma',sans-serif;
    }

    /* العناوين */
    h1, h2, h3, h4{
        color:var(--text-main) !important;
    }
    .accent-text{
        color:var(--accent-blue) !important;
    }

    /* بطاقة الهيدر الرئيسية */
    .main-header{
        background:linear-gradient(135deg, #1a1d24 0%, #14161b 100%);
        border:1px solid var(--border-soft);
        border-radius:18px;
        padding:35px 30px;
        text-align:center;
        margin-bottom:25px;
        box-shadow:0 4px 20px rgba(0,0,0,0.4);
    }
    .main-header h1{
        font-size:3rem;
        font-weight:800;
        letter-spacing:2px;
        margin-bottom:5px;
        color:var(--accent-blue) !important;
    }
    .main-header p{
        color:var(--text-secondary);
        font-size:1.2rem;
        letter-spacing:1px;
        margin:0;
    }

    /* بطاقات عامة (Cards) */
    .card{
        background-color:var(--bg-card);
        border:1px solid var(--border-soft);
        border-radius:16px;
        padding:22px;
        margin-bottom:18px;
        box-shadow:0 2px 10px rgba(0,0,0,0.3);
    }
    .card h3{
        color:var(--accent-blue) !important;
        margin-top:0;
    }
    .card p, .card li{
        color:var(--text-secondary);
        font-size:1.02rem;
        line-height:1.7;
    }

    /* شارة السعر/الجائزة */
    .badge-green{
        display:inline-block;
        background-color:rgba(46,204,113,0.15);
        color:var(--accent-green) !important;
        border:1px solid var(--accent-green);
        border-radius:30px;
        padding:5px 16px;
        font-weight:700;
        font-size:0.95rem;
        margin:4px;
    }
    .badge-blue{
        display:inline-block;
        background-color:rgba(74,144,226,0.15);
        color:var(--accent-blue) !important;
        border:1px solid var(--accent-blue);
        border-radius:30px;
        padding:5px 16px;
        font-weight:700;
        font-size:0.95rem;
        margin:4px;
    }

    /* تنبيه امتلاء البطولة */
    .full-alert{
        background-color:rgba(231,76,60,0.15);
        border:1.5px solid var(--accent-red);
        color:#ff6b5b !important;
        text-align:center;
        font-weight:800;
        font-size:1.3rem;
        padding:18px;
        border-radius:14px;
        margin-top:10px;
    }

    /* عداد المشاركين */
    .counter-box{
        text-align:center;
        background-color:var(--bg-card);
        border:1px solid var(--border-soft);
        border-radius:14px;
        padding:14px;
        margin-bottom:14px;
    }
    .counter-box .num{
        font-size:2.2rem;
        font-weight:800;
        color:var(--accent-green);
    }
    .counter-box .lbl{
        color:var(--text-secondary);
        font-size:0.95rem;
    }

    /* أزرار Streamlit */
    .stButton>button{
        background-color:var(--accent-blue);
        color:#ffffff;
        border:none;
        border-radius:10px;
        padding:10px 24px;
        font-weight:700;
        transition:all .2s ease-in-out;
        width:100%;
    }
    .stButton>button:hover{
        background-color:#3a78c2;
        box-shadow:0 0 12px rgba(74,144,226,0.5);
        color:#ffffff;
    }
    .stButton>button:disabled{
        background-color:#3a3d45;
        color:#7a7e88;
    }

    /* حقول الإدخال */
    .stTextInput>div>div>input,
    .stTextArea textarea,
    .stSelectbox>div>div,
    .stTimeInput input{
        background-color:#0f1115 !important;
        color:var(--text-main) !important;
        border:1px solid var(--border-soft) !important;
        border-radius:8px !important;
    }

    /* فواصل خطية */
    hr{
        border-color:var(--border-soft);
    }

    /* تذييل الصفحة */
    .footer-box{
        text-align:center;
        color:var(--text-secondary);
        padding:25px 0;
        margin-top:30px;
        border-top:1px solid var(--border-soft);
        font-size:0.9rem;
    }

    /* قسم التصويت */
    .vote-question{
        font-weight:700;
        color:var(--text-main);
        font-size:1.05rem;
        margin-bottom:8px;
    }
    .vote-percent{
        color:var(--accent-green);
        font-weight:800;
    }

    /* تنسيق صفوف آراء العملاء */
    .review-card{
        background-color:var(--bg-card);
        border:1px solid var(--border-soft);
        border-right:4px solid var(--accent-blue);
        border-radius:12px;
        padding:14px 18px;
        margin-bottom:12px;
    }
    .review-card .stars{
        color:#f1c40f;
        font-size:1.1rem;
    }
    .review-card .name{
        color:var(--accent-blue);
        font-weight:700;
    }
    .review-card .comment{
        color:var(--text-secondary);
        margin-top:4px;
    }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# ============================================================
#  3) تهيئة الذاكرة المؤقتة (Session State Initialization)
# ============================================================
# st.session_state يخزن البيانات طوال مدة الجلسة (Session) في
# متصفح المستخدم، بحيث لا تضيع البيانات عند إعادة تشغيل الكود
# (وهو أمر يحدث طبيعياً مع Streamlit في كل تفاعل/Rerun).

MAX_PLAYERS = 20  # الحد الأقصى للمشاركين في البطولة

if "tournament_players" not in st.session_state:
    st.session_state.tournament_players = []      # قائمة أسماء المسجلين بالبطولة

if "bookings" not in st.session_state:
    st.session_state.bookings = []                # قائمة طلبات حجز الأجهزة

if "reviews" not in st.session_state:
    st.session_state.reviews = []                 # قائمة آراء وتقييمات العملاء

if "votes" not in st.session_state:
    # كل خيار تصويت يبدأ من صفر
    st.session_state.votes = {
        "كراسي قيمنغ مريحة (Gaming Chairs)": 0,
        "ألعاب جديدة (Call of Duty / GTA Online)": 0,
        "جهاز PS5 إضافي": 0,
        "شاشات بحجم أكبر (Curved Monitors)": 0,
    }

if "has_voted" not in st.session_state:
    st.session_state.has_voted = False             # لمنع المستخدم من التصويت أكثر من مرة بالجلسة


# ============================================================
#  4) الهيدر (Header Section)
# ============================================================
st.markdown(
    """
    <div class="main-header">
        <h1>🎮 S-GARAGE</h1>
        <p>Level Up Your Game</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# شريط تنقل بسيط (Tabs) لتنظيم محتوى الصفحة الواحدة
tabs = st.tabs([
    "🏠 الرئيسية",
    "🕹️ حجز جهاز",
    "🏆 البطولة الأسبوعية",
    "🗳️ صوت لنا",
    "⭐ آراء العملاء",
])


# ============================================================
#  5) قسم الرئيسية: أوقات العمل + الأجهزة المتوفرة
# ============================================================
with tabs[0]:
    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            <div class="card">
                <h3>⏰ أوقات العمل</h3>
                <p style="font-size:1.15rem; color:#ffffff;">
                    🟢 نستقبلكم <b>كل يوم</b> من
                </p>
                <p style="font-size:1.4rem; font-weight:800; color:#2ecc71;">
                    11:00 صباحاً ← 11:00 ليلاً
                </p>
                <p>أبواب S-GARAGE مفتوحة لكم طوال أيام الأسبوع بدون استثناء!</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="card">
                <h3>🖥️ أجهزتنا (Our Gear)</h3>
                <p>📺 <b>3 أجهزة PlayStation 4</b> جاهزة للعب الجماعي</p>
                <p>🚀 <b>جهاز واحد PlayStation 5</b>
                   <span class="badge-green">Next-Gen</span>
                </p>
                <p>كل الأجهزة مزودة بأحدث الألعاب وتحكمات أصلية مريحة للجلسات الطويلة.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="card" style="text-align:center;">
            <h3>👾 جاهز لتجربة لا تُنسى؟</h3>
            <p>احجز جهازك الآن من تبويب "حجز جهاز"، أو سجل بالبطولة الأسبوعية وربح 200 درهم!</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
#  6) قسم حجز الأجهزة (Booking Form)
# ============================================================
with tabs[1]:
    st.markdown("<div class='card'><h3>🕹️ احجز جهازك الآن</h3></div>", unsafe_allow_html=True)

    with st.form("booking_form", clear_on_submit=True):
        b_col1, b_col2 = st.columns(2)

        with b_col1:
            customer_name = st.text_input("👤 الاسم الكامل")
            customer_email = st.text_input("📧 البريد الإلكتروني")

        with b_col2:
            device_choice = st.selectbox("🎮 اختر الجهاز", ["PS4 (PlayStation 4)", "PS5 (PlayStation 5 - Next-Gen)"])
            booking_time = st.time_input("🕓 وقت الحجز المطلوب", value=datetime.time(18, 0))

        booking_date = st.date_input("📅 تاريخ الحجز", value=datetime.date.today())

        submit_booking = st.form_submit_button("✅ تأكيد الحجز")

        if submit_booking:
            if customer_name.strip() == "" or customer_email.strip() == "":
                st.error("⚠️ يرجى تعبئة الاسم والبريد الإلكتروني قبل تأكيد الحجز.")
            else:
                st.session_state.bookings.append({
                    "name": customer_name.strip(),
                    "email": customer_email.strip(),
                    "device": device_choice,
                    "date": str(booking_date),
                    "time": str(booking_time),
                })
                st.success(f"🎉 تم تأكيد حجزك يا {customer_name}! بانتظارك على جهاز {device_choice}.")

    # عرض قائمة الحجوزات المسجلة بالجلسة الحالية (اختياري للمتابعة)
    if st.session_state.bookings:
        st.markdown("---")
        st.markdown("#### 📋 الحجوزات المسجلة في هذه الجلسة")
        for idx, b in enumerate(reversed(st.session_state.bookings), start=1):
            st.markdown(
                f"""
                <div class="card" style="padding:14px;">
                    <b style="color:#4a90e2;">{idx}. {b['name']}</b> —
                    {b['device']} | 📅 {b['date']} | 🕓 {b['time']}
                </div>
                """,
                unsafe_allow_html=True,
            )


# ============================================================
#  7) قسم البطولة الأسبوعية (Weekly Tournament)
# ============================================================
with tabs[2]:
    st.markdown(
        """
        <div class="card">
            <h3>🏆 بطولة S-GARAGE الأسبوعية</h3>
            <p>⚽ لعبة: <b>FIFA / PES</b> &nbsp;|&nbsp; 📅 كل يوم <b>أحد</b></p>
            <span class="badge-blue">واجب المشاركة: 20 درهم</span>
            <span class="badge-green">🏅 الجائزة: 200 درهم</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    current_count = len(st.session_state.tournament_players)
    spots_left = MAX_PLAYERS - current_count

    # عداد المشاركين
    st.markdown(
        f"""
        <div class="counter-box">
            <div class="num">{current_count} / {MAX_PLAYERS}</div>
            <div class="lbl">عدد المسجلين حالياً في البطولة</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress(current_count / MAX_PLAYERS)

    is_full = current_count >= MAX_PLAYERS

    if is_full:
        # البطولة ممتلئة بالكامل -> تنبيه أحمر وزر التسجيل يختفي
        st.markdown(
            f"""
            <div class="full-alert">
                🚫 البطولة ممتلئة بالكامل! ({current_count}/{MAX_PLAYERS})
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        # نموذج التسجيل (يظهر فقط إذا بقي مكان متاح)
        with st.form("tournament_form", clear_on_submit=True):
            player_name = st.text_input(f"✍️ اسمك الكامل للتسجيل (تبقى {spots_left} مقاعد متاحة)")
            join_btn = st.form_submit_button("🔥 سجل اسمك في البطولة")

            if join_btn:
                cleaned_name = player_name.strip()
                if cleaned_name == "":
                    st.warning("⚠️ يرجى كتابة اسمك قبل التسجيل.")
                elif cleaned_name in st.session_state.tournament_players:
                    st.warning("⚠️ هذا الاسم مسجل بالفعل في البطولة!")
                elif len(st.session_state.tournament_players) >= MAX_PLAYERS:
                    st.error("🚫 عذراً، البطولة امتلأت للتو قبل أن تكمل تسجيلك!")
                else:
                    st.session_state.tournament_players.append(cleaned_name)
                    st.success(f"✅ تم تسجيلك بنجاح يا {cleaned_name}! بالتوفيق في البطولة 🔥")
                    st.rerun()

    # عرض قائمة المشاركين المسجلين حالياً
    if st.session_state.tournament_players:
        st.markdown("---")
        st.markdown("#### 📋 قائمة المشاركين المسجلين")
        list_cols = st.columns(2)
        for i, name in enumerate(st.session_state.tournament_players):
            with list_cols[i % 2]:
                st.markdown(
                    f"""
                    <div class="card" style="padding:10px 16px; margin-bottom:8px;">
                        🎮 <b style="color:#ffffff;">{i + 1}.</b> {name}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


# ============================================================
#  8) قسم التصويت المجتمعي (Community Voting)
# ============================================================
with tabs[3]:
    st.markdown(
        """
        <div class="card">
            <h3>🗳️ صوت لما تحب نضيفوه في S-GARAGE</h3>
            <p>رأيك يهمنا! صوت على الإضافة التي تحب نشوفها قريباً في الصالة.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    total_votes = sum(st.session_state.votes.values())

    if not st.session_state.has_voted:
        choice = st.radio(
            "اختر اقتراحك المفضل:",
            list(st.session_state.votes.keys()),
        )
        if st.button("📩 أرسل تصويتي"):
            st.session_state.votes[choice] += 1
            st.session_state.has_voted = True
            st.success("🎉 شكراً على تصويتك! نتائج التصويت محدثة بالأسفل.")
            st.rerun()
    else:
        st.info("✅ لقد قمت بالتصويت بالفعل في هذه الجلسة. شكراً لمشاركتك!")

    st.markdown("---")
    st.markdown("#### 📊 نتائج التصويت الحالية")

    total_votes = sum(st.session_state.votes.values())  # إعادة حسابها بعد أي تحديث
    for option, count in st.session_state.votes.items():
        percentage = (count / total_votes * 100) if total_votes > 0 else 0
        st.markdown(
            f"""<p class="vote-question">{option}
            <span class="vote-percent">({percentage:.0f}% — {count} صوت)</span></p>""",
            unsafe_allow_html=True,
        )
        st.progress(percentage / 100)


# ============================================================
#  9) قسم آراء العملاء والتقييم (Reviews & Rating)
# ============================================================
with tabs[4]:
    st.markdown(
        """
        <div class="card">
            <h3>⭐ شاركنا رأيك</h3>
            <p>تجربتك تهمنا! قيّم زيارتك لـ S-GARAGE وشاركنا ملاحظاتك.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("review_form", clear_on_submit=True):
        r_col1, r_col2 = st.columns([2, 1])
        with r_col1:
            reviewer_name = st.text_input("👤 اسمك")
        with r_col2:
            rating = st.select_slider(
                "⭐ تقييمك (من 1 إلى 5 نجوم)",
                options=[1, 2, 3, 4, 5],
                value=5,
            )

        comment = st.text_area("💬 تعليقك / رأيك")
        submit_review = st.form_submit_button("📤 إرسال التقييم")

        if submit_review:
            if reviewer_name.strip() == "" or comment.strip() == "":
                st.warning("⚠️ يرجى كتابة اسمك وتعليقك قبل الإرسال.")
            else:
                st.session_state.reviews.append({
                    "name": reviewer_name.strip(),
                    "rating": rating,
                    "comment": comment.strip(),
                })
                st.success("🙏 شكراً لمشاركتك رأيك معنا!")

    # عرض الآراء المسجلة (الأحدث أولاً)
    if st.session_state.reviews:
        st.markdown("---")
        st.markdown("#### 💬 آخر آراء الزبائن")
        for rev in reversed(st.session_state.reviews):
            stars_html = "⭐" * rev["rating"] + "☆" * (5 - rev["rating"])
            st.markdown(
                f"""
                <div class="review-card">
                    <span class="name">{rev['name']}</span>
                    &nbsp;<span class="stars">{stars_html}</span>
                    <div class="comment">{rev['comment']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
    else:
        st.markdown(
            "<p style='color:#b3b8c2;'>لا توجد آراء بعد. كن أول من يشارك رأيه! 🎮</p>",
            unsafe_allow_html=True,
        )


# ============================================================
#  10) التذييل (Footer)
# ============================================================
st.markdown(
    """
    <div class="footer-box">
        🎮 S-GARAGE — Level Up Your Game | جميع الحقوق محفوظة © 2026
    </div>
    """,
    unsafe_allow_html=True,
)