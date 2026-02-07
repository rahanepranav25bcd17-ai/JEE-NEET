import streamlit as st
import time
from datetime import date

# --- 1. APP CONFIGURATION ---
st.set_page_config(
    page_title="Teleport | By Pranav",
    page_icon="⛩️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. STATE MANAGEMENT ---
if 'notes' not in st.session_state:
    st.session_state.notes = ""
if 'teleported' not in st.session_state:
    st.session_state.teleported = False
if 'last_target' not in st.session_state:
    st.session_state.last_target = None
if 'current_flashcard' not in st.session_state:
    st.session_state.current_flashcard = 0

# --- 3. CUSTOM CSS ---
def local_css():
    st.markdown("""
    <style>
    /* Background */
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1545569341-9eb8b30979d9?q=80&w=2070&auto=format&fit=crop");
        background-size: cover;
        background-attachment: fixed;
    }
    
    /* Overlay */
    .stApp::before {
        content: "";
        position: absolute;
        top: 0; left: 0; width: 100%; height: 100%;
        background: rgba(0, 0, 0, 0.85);
        z-index: -1;
    }

    /* Glass Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 16px;
        padding: 25px;
        margin-bottom: 25px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }

    /* Text Visibility */
    h1, h2, h3, h4, p, li, label, span, div { color: #ffffff !important; }
    
    /* Inputs */
    .stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] {
        color: #ffffff !important;
        background-color: rgba(255, 255, 255, 0.1) !important;
    }
    
    /* Placeholders */
    ::placeholder { color: #e0e0e0 !important; opacity: 1; }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #FF4B4B 0%, #FF9068 100%);
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: bold;
    }

    /* Flashcards */
    .flashcard {
        background-color: #ffffff;
        color: #000000 !important;
        padding: 40px;
        border-radius: 12px;
        text-align: center;
        font-size: 22px;
        font-weight: bold;
        min-height: 180px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-bottom: 5px solid #FF4B4B;
    }
    .flashcard p { color: #000000 !important; }
    </style>
    """, unsafe_allow_html=True)

local_css()

# --- 4. DATA ---
flashcards_db = [
    {"q": "Physics: Formula for Kinetic Energy?", "a": "KE = 1/2 mv²"},
    {"q": "Chem: pH of pure water at 25°C?", "a": "7"},
    {"q": "Bio: Powerhouse of the cell?", "a": "Mitochondria"},
    {"q": "Math: Derivative of sin(x)?", "a": "cos(x)"},
]

pyq_db = {
    "Physics": [
        {"q": "Dimension of Planck's Constant?", "a": "ML²T⁻¹", "year": "JEE 2023"},
        {"q": "Unit of Magnetic Flux?", "a": "Weber (Wb)", "year": "NEET 2022"}
    ],
    "Chemistry": [
        {"q": "Shape of NH3 molecule?", "a": "Trigonal Pyramidal", "year": "JEE 2021"},
        {"q": "Main ore of Aluminum?", "a": "Bauxite", "year": "NEET 2020"}
    ],
    "Mathematics": [
        {"q": "Value of i^4?", "a": "1", "year": "JEE 2022"},
        {"q": "Slope of line y = 3x + 2?", "a": "3", "year": "JEE 2020"}
    ],
    "Biology": [
        {"q": "Universal Donor Blood Group?", "a": "O Negative", "year": "NEET 2021"},
        {"q": "Number of bones in human body?", "a": "206", "year": "NEET 2019"}
    ]
}

# --- 5. SECTIONS ---

def render_sidebar():
    with st.sidebar:
        st.title("⛩️ Teleport")
        st.caption("**BY PRANAV**")
        st.markdown("---")
        selected = st.radio("Navigate", ["🚀 Teleport Hub", "📝 Notes", "📚 Resources", "🧠 Practice", "🧘 Zen Mode"])
        
        st.markdown("---")
        st.subheader("⏳ Countdown")
        
        target_year = st.selectbox("Target Year", [2027, 2028, 2029])
        exam_type = st.radio("Exam", ["JEE Main", "NEET"])
        
        today = date.today()
        
        if exam_type == "JEE Main":
            exam_date = date(target_year, 1, 24)
        else:
            exam_date = date(target_year, 5, 5)
            
        days = (exam_date - today).days
        st.metric(f"Days to {exam_type} {target_year}", f"{days} Days", "Keep grinding")
        return selected

def section_teleport_hub():
    st.title("🚀 Teleport Hub")
    st.caption("Select your destination. The portal is currently closed.")
    
    target = st.selectbox("Choose Your Future Home:", ["IIT Bombay", "AIIMS Delhi"])
    
    if target != st.session_state.last_target:
        st.session_state.teleported = False
        st.session_state.last_target = target

    st.markdown("---")

    if not st.session_state.teleported:
        st.markdown(f"### 🔒 Destination Locked: {target}")
        st.write("Click below to open the neural link.")
        
        if st.button("INITIATE TELEPORT", use_container_width=True):
            progress_text = "Establishing Connection..."
            my_bar = st.progress(0, text=progress_text)

            for percent_complete in range(100):
                time.sleep(0.02)
                if percent_complete == 30: my_bar.text("Warping Spacetime...")
                if percent_complete == 60: my_bar.text(f"Entering {target} Campus...")
                if percent_complete == 90: my_bar.text("Stabilizing Atmosphere...")
                my_bar.progress(percent_complete + 1)
            
            time.sleep(0.5)
            my_bar.empty()
            st.session_state.teleported = True
            st.balloons()
            st.rerun()

    if st.session_state.teleported:
        st.success(f"You have arrived at {target}.")
        
        col1, col2 = st.columns([1.5, 1])
        
        with col1:
            if target == "IIT Bombay":
                st.markdown("### 🌧️ A Rainy Evening at Powai Lake")
                st.video("https://www.youtube.com/watch?v=BgXaxIogQcU") 
                st.caption("Imagine walking here after your final semester exams.")
                
            elif target == "AIIMS Delhi":
                st.markdown("### 🩺 The Apron Life")
                st.video("https://www.youtube.com/watch?v=7bGBGzvRIjg")
                st.caption("The corridors where India's best doctors walk. Soon, you will be one of them.")

        with col2:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.subheader("🎧 Put on Headphones")
            
            if target == "IIT Bombay":
                st.write("**Current Vibe:** Mumbai Monsoon & Lake Breeze")
                st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-15.mp3") 
                st.markdown("""
                **Did you know?**
                IIT Bombay has a hidden spot called the **'Boat House'**. 
                Legend says if you watch the sunset there with a cup of canteen chai, all your stress vanishes.
                """)
                
            elif target == "AIIMS Delhi":
                st.write("**Current Vibe:** Library Focus & Birds")
                st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-16.mp3") 
                st.markdown("""
                **Did you know?**
                The AIIMS library is open 24/7. 
                There is a specific chair where toppers have studied for decades. 
                
                *That chair belongs to you in 2026.*
                """)
            st.markdown('</div>', unsafe_allow_html=True)
        
        if st.button("Close Portal (Return to Base)", use_container_width=True):
            st.session_state.teleported = False
            st.rerun()

def section_notes():
    st.title("📝 Focus Notes")
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.caption("Write your thoughts here. They will disappear when you close the tab unless saved.")
    
    st.session_state.notes = st.text_area(
        "Start writing...", 
        value=st.session_state.notes, 
        height=400, 
        placeholder="Type your lecture notes, formulas to remember, or tasks here..."
    )
    
    st.download_button("💾 Save to Computer", st.session_state.notes, "teleport_notes.txt")
    st.markdown('</div>', unsafe_allow_html=True)

def section_resources():
    st.title("📚 Resources")
    
    tab1, tab2 = st.tabs(["📖 NCERT Textbooks", "⚡ Full Formula Sheets"])
    
    with tab1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("🌐 Official NCERT Downloads")
        st.write("Access the official books for all subjects directly below.")
        
        c1, c2 = st.columns(2)
        with c1:
            st.link_button("Download Physics NCERT", "https://ncert.nic.in/textbook.php")
            st.link_button("Download Chemistry NCERT", "https://ncert.nic.in/textbook.php?kemh1=0-14")
        with c2:
            st.link_button("Download Mathematics NCERT", "https://ncert.nic.in/textbook.php?kemh1=0-14")
            st.link_button("Download Biology NCERT", "https://ncert.nic.in/textbook.php")
            
        st.caption("These links take you to the official government portal.")
        st.markdown('</div>', unsafe_allow_html=True)
        
    with tab2:
        st.markdown('<div class="glass-card"><h3>Complete Handbooks</h3>', unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### 📐 Mathematics")
            st.link_button("Download Full Math Handbook (PDF)", "https://homepage.ntu.edu.tw/~wttsai/MathModel/Mathematical%20Formula%20Handbook.pdf")
        with col2:
            st.markdown("#### 🧪 Chemistry")
            st.link_button("Download Full Chemistry Booklet (PDF)", "https://d13mk4zmvuctmz.cloudfront.net/assets/pdf/important%20formulae%20in%20chemistry-min.pdf")
        
        st.markdown("---")
        st.markdown("#### ⚛️ Physics")
        st.link_button("Download Physics Formulas (PDF)", "https://secure-media.collegeboard.org/digitalServices/pdf/ap/ap-physics-1-equations-table.pdf")
        st.markdown('</div>', unsafe_allow_html=True)

def section_practice():
    st.title("🧠 Practice")
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.write("### 🚀 MARKS App Integration")
    st.link_button("🔥 Open MARKS App", "https://web.getmarks.app/")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.subheader("⚡ Quick Warmup")
    mode = st.selectbox("Mode", ["PYQs", "Flashcards"])
    
    if mode == "PYQs":
        sub = st.selectbox("Subject", ["Physics", "Chemistry", "Mathematics", "Biology"])
        questions = pyq_db.get(sub, [])
        if questions:
            for i, item in enumerate(questions):
                with st.expander(f"Q: {item['year']}"):
                    st.write(item['q'])
                    if st.button("Answer", key=f"btn_{sub}_{i}"):
                        st.info(item['a'])
        else:
            st.warning("No questions loaded for this subject yet.")
    else:
        if st.button("Next Card ➡️", use_container_width=True):
            st.session_state.current_flashcard = (st.session_state.current_flashcard + 1) % len(flashcards_db)
        card = flashcards_db[st.session_state.current_flashcard]
        st.markdown(f'<div class="flashcard"><p>{card["q"]}</p></div>', unsafe_allow_html=True)
        if st.checkbox("Show Answer"):
            st.success(card["a"])

def section_zen():
    st.title("🧘 Zen Mode")
    st.markdown('<div class="glass-card"><h3>Nature Sounds & Breathing</h3>', unsafe_allow_html=True)
    
    sound_choice = st.selectbox("Select Ambience", ["Rain", "Forest", "Waves"])
    
    if sound_choice == "Rain":
        audio_url = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-15.mp3" 
    elif sound_choice == "Forest":
        audio_url = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-16.mp3" 
    else:
        audio_url = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3" 
        
    st.audio(audio_url)
    st.caption(f"Playing: {sound_choice} Ambience")
    
    st.markdown("---")
    if st.button("Start Breathing Exercise"):
        bar = st.progress(0)
        status = st.empty()
        for _ in range(2):
            status.write("😤 INHALE (4s)")
            time.sleep(4)
            bar.progress(33)
            status.write("😐 HOLD (7s)")
            time.sleep(7)
            bar.progress(66)
            status.write("😮‍💨 EXHALE (8s)")
            time.sleep(8)
            bar.progress(100)
        status.success("Relaxed?")
    st.markdown('</div>', unsafe_allow_html=True)

# --- 6. MAIN ---
def main():
    page = render_sidebar()
    if page == "🚀 Teleport Hub": section_teleport_hub()
    elif page == "📝 Notes": section_notes()
    elif page == "📚 Resources": section_resources()
    elif page == "🧠 Practice": section_practice()
    elif page == "🧘 Zen Mode": section_zen()

if __name__ == "__main__":
    main()