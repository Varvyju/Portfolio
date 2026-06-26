import streamlit as st
import json
import os
import datetime
import google.generativeai as genai

# 1. Page Configuration
st.set_page_config(
    page_title="Varun Sameeran Namavali — Vision_Architect",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. CSS Injections
def load_css(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            css = f.read()
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

load_css("style.css")

# 3. Data Structures
STATS = [
    {"val": "10+", "lbl": "Hackathons", "color": "indigo"},
    {"val": "🥇 1st", "lbl": "GroundRun 1.0", "color": "amber"},
    {"val": "95.71%", "lbl": "PromptWars Best", "color": "emerald"},
    {"val": "GSoC", "lbl": "2026 Contributor", "color": "rose"},
    {"val": "Def. HC", "lbl": "Data Analyst", "color": ""}
]

PROJECTS = [
    {
        "title": "QA Intelligence Pipeline",
        "desc": "Multi-agent QA system on QpiAI AgentHive — live GitHub MCP integration pulling real CCExtractor PRs, Agentic RAG, and Persistent Memory. Won GroundRun 1.0 under team Vision_Architect. Published to AgentHive Marketplace.",
        "badge": "🥇 1st Place — GroundRun 1.0",
        "badge_class": "win",
        "metric": {"val": "4-Agent", "lbl": "Autonomous Pipeline"},
        "tags": ["QpiAI AgentHive", "GitHub MCP", "Agentic RAG", "Persistent Memory"],
        "link": "https://github.com/Varvyju",
        "category": "AI & Agents",
        "accent_class": "featured"
    },
    {
        "title": "VyaparIQ Medical",
        "desc": "Fully serverless AI platform for Indian medical stores. AWS Bedrock Nova Pro + Lambda + DynamoDB + S3 + Streamlit. ₹6,000 Cr waste market. ₹500/month, 37.5X customer ROI. Winner — AWS AI for Bharat 2026.",
        "badge": "⚡ Live Deployed",
        "badge_class": "live",
        "metric": {"val": "Winner", "lbl": "AWS Bharat 2026"},
        "tags": ["AWS Bedrock", "Lambda", "DynamoDB", "Streamlit"],
        "link": "https://vyapariqmedical.streamlit.app",
        "category": "AI & Agents",
        "accent_class": "amber-accent"
    },
    {
        "title": "Sentinel",
        "desc": "AI crypto scam detection on Solana — Guardian AI core + ElevenLabs voice alerts + x402 micropayments. Real-time on-chain fraud prevention for DeFi users.",
        "badge": "🔐 Blockchain",
        "badge_class": "ai",
        "metric": None,
        "tags": ["Solana", "FastAPI", "ElevenLabs", "x402"],
        "link": "https://github.com/Varvyju",
        "category": "Web3 & Blockchain",
        "accent_class": "rose-accent"
    },
    {
        "title": "SahiDawa Guardian",
        "desc": "Medication safety agent with NVIDIA NIM + Gemini Vision. Submitted to Hackhome Inauguration General Track. Scans prescriptions, flags dangerous drug interactions in real-time.",
        "badge": "⚡ Health-Tech",
        "badge_class": "live",
        "metric": None,
        "tags": ["NVIDIA NIM", "Gemini Vision", "FastAPI"],
        "link": "https://github.com/Varvyju",
        "category": "Health-Tech",
        "accent_class": "emerald-accent"
    },
    {
        "title": "PharmaSense Agent",
        "desc": "Explainable multi-step reasoning agent for Microsoft Agents League Hackathon 2026. Deployed on Render + Vercel. Transparent pharmaceutical AI with citation-grounded responses.",
        "badge": "🧠 Agent",
        "badge_class": "ai",
        "metric": None,
        "tags": ["Multi-agent", "Vercel", "Render"],
        "link": "https://github.com/Varvyju",
        "category": "AI & Agents",
        "accent_class": ""
    },
    {
        "title": "NirogPath",
        "desc": "Offline multimodal TB screening using Gemma 4 + Ollama — built for Kaggle Gemma 4 Good Hackathon. Works entirely on-device for rural health workers without internet access.",
        "badge": "🏥 Offline AI",
        "badge_class": "ai",
        "metric": None,
        "tags": ["Gemma 4", "Ollama", "Multimodal"],
        "link": "https://github.com/Varvyju",
        "category": "AI & Agents",
        "accent_class": "amber-accent"
    },
    {
        "title": "Ultimate Alarm Clock III",
        "desc": "Accepted GSoC 2026 contributor. Completed PRs #921 (debugPrint migration, 30 print() calls across 7 files) and #922 (withOpacity → .withValues() deprecation fixes across ~40 files).",
        "badge": "GSoC 2026 — CCExtractor",
        "badge_class": "gsoc",
        "metric": None,
        "tags": ["Flutter", "Dart", "Open Source"],
        "link": "https://github.com/CCExtractor/ultimate_alarm_clock",
        "category": "Open Source",
        "accent_class": "emerald-accent"
    },
    {
        "title": "PromptWars: Virtual",
        "desc": "Bi-weekly Hack2Skill series on Google Cloud/Cloud Run. Submitted VenueFlow (95.04%), ElectIQ (95.71%), CarbonIQ — consistently top-tier across Code Quality, Security, and Efficiency metrics.",
        "badge": "Top Score 95.71%",
        "badge_class": "win",
        "metric": None,
        "tags": ["Google Cloud", "Cloud Run", "Hack2Skill"],
        "link": "https://github.com/Varvyju",
        "category": "Open Source",
        "accent_class": ""
    }
]

HACKATHONS = [
    {
        "date": "2025 — 2026",
        "name": "GroundRun 1.0",
        "desc": "QA Intelligence Pipeline — 4-agent system on QpiAI AgentHive with live GitHub MCP",
        "project": "→ Team Vision_Architect (Varsan, Visate Nag, Praneeth Aluguri)",
        "result": "🥇 1st Place",
        "res_class": "win"
    },
    {
        "date": "Jun 2026",
        "name": "PromptWars: Virtual — Challenge 2",
        "desc": "ElectIQ — election intelligence platform on Google Cloud Run",
        "project": "→ @Vision_Architect · Hack2Skill",
        "result": "95.71%",
        "res_class": "top"
    },
    {
        "date": "May 2026",
        "name": "Microsoft Agents League Hackathon 2026",
        "desc": "PharmaSense Agent — explainable multi-step reasoning agent for pharmaceutical AI",
        "project": "→ Deployed on Vercel + Render",
        "result": "Submitted",
        "res_class": "sub"
    },
    {
        "date": "May 2026",
        "name": "AI Vibe Sprint Bengaluru",
        "desc": "Satark AI — scam detection platform deployed at before-you-click.emergent.host",
        "project": "→ Live deployment",
        "result": "Deployed",
        "res_class": "sub"
    },
    {
        "date": "Apr 2026",
        "name": "Zero to Agent Bengaluru",
        "desc": "Guardian AI — scam detection agent on v0 + Vercel MCP. Presented at local demo slot",
        "project": "→ Live on Vercel",
        "result": "Demo'd",
        "res_class": "sub"
    },
    {
        "date": "Apr 2026",
        "name": "AWS AI for Bharat 2026",
        "desc": "VyaparIQ Medical — serverless AI platform for Indian medical stores",
        "project": "→ Live at vyapariqmedical.streamlit.app",
        "result": "Winner",
        "res_class": "win"
    },
    {
        "date": "Apr 2026",
        "name": "Monad Blitz Bangalore V4",
        "desc": "GigProof/MazdoorPay — Solana + Sarvam AI informal worker payment verification",
        "project": "→ @Vision_Architect",
        "result": "Submitted",
        "res_class": "sub"
    },
    {
        "date": "2025",
        "name": "Recursive Hackathon (National)",
        "desc": "IPMS — Random Forest predictive maintenance system for industrial equipment",
        "project": "→ Team entry · National stage",
        "result": "🥈 Runner-up",
        "res_class": "win"
    }
]

SKILLS_AI = [
    ("Python", 95, ""),
    ("LLM / Agents", 90, ""),
    ("AWS Bedrock", 85, ""),
    ("Computer Vision", 80, ""),
    ("Scikit-learn", 80, "")
]

SKILLS_DATA = [
    ("Databricks", 85, "amber"),
    ("Snowflake", 85, "amber"),
    ("SQL", 90, "amber"),
    ("AWS (S3/Lambda)", 80, "amber"),
    ("Google Cloud", 75, "amber")
]

SKILLS_DEV = [
    ("Flutter / Dart", 90, "emerald"),
    ("FastAPI", 85, "emerald"),
    ("Docker", 80, "emerald"),
    ("Solana / Web3", 70, "emerald"),
    ("Vercel / Render", 85, "emerald")
]

# 4. Helper Functions
def render_project_card(proj):
    badge_html = ""
    if proj.get("badge"):
        badge_html = f'<span class="proj-badge {proj["badge_class"]}">{proj["badge"]}</span>'
        
    metric_html = ""
    if proj.get("metric"):
        m = proj["metric"]
        metric_html = f'<div class="metric-pill"><div class="metric-val">{m["val"]}</div><div class="metric-lbl">{m["lbl"]}</div></div>'
        
    tags_html = "".join([f'<span class="proj-tag">{tag}</span>' for tag in proj["tags"]])
    
    accent_class = proj.get("accent_class", "")
    card_class = f"proj-card {accent_class}"
    if accent_class == "featured":
        card_class = "proj-card featured"
        
    link_class = "proj-link"
    if "amber" in accent_class or accent_class == "featured":
        link_class = "proj-link amber-link"
        
    html = (
        f'<div class="{card_class}">'
        f'{badge_html}'
        f'<div class="proj-title">{proj["title"]}</div>'
        f'{metric_html}'
        f'<div class="proj-desc">{proj["desc"]}</div>'
        f'<div class="proj-tags">{tags_html}</div>'
        f'<a class="{link_class}" href="{proj["link"]}" target="_blank">Explore project →</a>'
        f'</div>'
    )
    return html

def render_hack_item(hack):
    result_class = hack.get("res_class", "sub")
    html = (
        f'<div class="hack-item">'
        f'<div class="hack-meta">'
        f'<div class="hack-name">{hack["name"]}</div>'
        f'<div class="hack-date">{hack["date"]}</div>'
        f'</div>'
        f'<div class="hack-desc">{hack["desc"]}</div>'
        f'<div class="hack-meta" style="margin-top: 8px; margin-bottom: 0;">'
        f'<div class="hack-project">{hack["project"]}</div>'
        f'<div class="hack-result {result_class}">{hack["result"]}</div>'
        f'</div>'
        f'</div>'
    )
    return html

def render_skill_group(label, skills):
    items_html = ""
    for skill_name, val, bar_color in skills:
        color_class = f" {bar_color}" if bar_color else ""
        items_html += (
            f'<div class="skill-item">'
            f'<span class="skill-name">{skill_name}</span>'
            f'<div class="skill-bar-wrap">'
            f'<div class="skill-bar{color_class}" style="width: {val}%;"></div>'
            f'</div>'
            f'</div>'
        )
    html = f'<div class="skill-group"><div class="skill-group-label">{label}</div>{items_html}</div>'
    return html

def save_message(name, email, subject, message):
    filepath = "messages.json"
    new_msg = {
        "name": name,
        "email": email,
        "subject": subject,
        "message": message,
        "timestamp": datetime.datetime.now().isoformat()
    }
    
    if os.path.exists(filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
                if not isinstance(data, list):
                    data = []
        except Exception:
            data = []
    else:
        data = []
        
    data.append(new_msg)
    
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def ask_ai_double(user_message, chat_history):
    # Retrieve key: support both standard GEMINI_API_KEY or GOOGLE_API_KEY
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        # Fallback offline local mock AI double responses
        msg = user_message.lower()
        if "project" in msg or "build" in msg or "work" in msg:
            return (
                "I have built a variety of data, AI agent, and Web3 tools. "
                "Some of my favorites include **VyaparIQ Medical** (AWS AI for Bharat winner), "
                "**QA Intelligence Pipeline** (GroundRun 1.0 winner), and **Sentinel** (a Solana scam protection bot). "
                "You can see them in detail inside the 'Selected Builds' tab!"
            )
        elif "hackathon" in msg or "win" in msg:
            return (
                "I am quite active in the hackathon circuit under my handle **Vision_Architect**! "
                "I won 1st place at GroundRun 1.0, won the AWS AI for Bharat 2026 hackathon, and "
                "consistently hit high scores (up to 95.71%) in PromptWars. It's a great playground for testing cutting-edge tech."
            )
        elif "skill" in msg or "tech" in msg or "stack" in msg:
            return (
                "My technical stack is centered on Python, LLM development, and cloud data platforms. "
                "I work extensively with AWS Bedrock, Databricks, Snowflake, and SQL. On the frontend and mobile, "
                "I write Flutter/Dart (I'm a GSoC 2026 contributor for CCExtractor). Check out the 'Technical Stack' tab!"
            )
        elif "contact" in msg or "hire" in msg or "reach" in msg:
            return (
                "You can reach me at **varunnamavali@gmail.com**. You can also connect with me "
                "on LinkedIn (@varun-namavali) or check out my repos on GitHub (@Varvyju). "
                "Alternatively, drop a message right here in the 'Contact Hub' tab!"
            )
        else:
            return (
                "Hello! I am Varun's AI Double. Currently running in offline mode because the GEMINI_API_KEY env variable is not configured. "
                "Ask me about my projects, hackathons, technical skills, or where to contact me!"
            )
    else:
        try:
            genai.configure(api_key=api_key)
            system_prompt = (
                "You are Varun Sameeran Namavali's digital double, an AI chatbot on his portfolio website. "
                "You speak in the first person as Varun. "
                "Keep responses professional, concise, tech-savvy, and warm. "
                "Varun is a Data Science Analyst at Definitive Healthcare (Analytical Wizards) in Bengaluru, a GSoC 2026 contributor for CCExtractor, "
                "and an active hackathon builder under the handle 'Vision_Architect'. "
                "Here is Varun's portfolio info:\n"
                "- Role: Data Science Analyst @ Definitive Healthcare, Bengaluru. BE graduate (2025 class, BNMIT, CGPA 7.44).\n"
                "- Projects: QA Intelligence Pipeline (GroundRun 1.0 winner, 4-agent autonomous pipeline on QpiAI AgentHive), "
                "VyaparIQ Medical (AWS AI for Bharat 2026 winner, Bedrock Nova Pro + Streamlit), "
                "Sentinel (Solana scam detection with ElevenLabs voice), SahiDawa Guardian (NVIDIA NIM/Gemini Vision), "
                "NirogPath (Offline Gemma 4 TB screening), PharmaSense Agent (Microsoft Agents League), "
                "Ultimate Alarm Clock III (GSoC 2026 Flutter CCExtractor debug migrations).\n"
                "- Technical skills: Python, LLM/Agents, Databricks, Snowflake, SQL, AWS, Google Cloud, Flutter/Dart, FastAPI, Docker, Solana.\n"
                "- Hackathons: 10+ events, 1st place GroundRun 1.0, AWS AI for Bharat winner, PromptWars best 95.71%, Monad Blitz Bangalore, Recursive national stage.\n"
                "Respond directly as Varun. Keep responses short (1-2 paragraphs max) so it fits chat interfaces."
            )
            
            # Format messages for Gemini API
            # Gemini chat expects role 'user' and 'model'
            contents = []
            for role, text in chat_history:
                role_mapped = "user" if role == "user" else "model"
                contents.append({"role": role_mapped, "parts": [text]})
            
            # Initialize model with system instructions
            model = genai.GenerativeModel(
                model_name="gemini-1.5-flash",
                system_instruction=system_prompt
            )
            
            # Start chat session and send the latest message
            chat = model.start_chat(history=contents)
            response = chat.send_message(user_message)
            return response.text
        except Exception as e:
            return f"Error contacting AI Double service: {str(e)}. (Offline Fallback response): I am Varun, an AI Builder from Bangalore. Check out my projects and skills tabs, or contact me at varunnamavali@gmail.com!"

# 5. Session State Initialization
if "terminal_history" not in st.session_state:
    st.session_state.terminal_history = [
        {"prompt": "~$", "text": "whoami", "cls": "cmd"},
        {"prompt": "", "text": "varun_namavali · Vision_Architect · AI Builder", "cls": "amber"},
        {"prompt": "~$", "text": "cat role.txt", "cls": "cmd"},
        {"prompt": "", "text": "Data Science Analyst @ Definitive Healthcare · Bengaluru", "cls": "emerald"},
        {"prompt": "~$", "text": "ls hackathons/", "cls": "cmd"},
        {"prompt": "", "text": "GroundRun_1st/  PromptWars_95pct/  10+_events/", "cls": ""},
        {"prompt": "~$", "text": "echo $STATUS", "cls": "cmd"},
        {"prompt": "", "text": "▶ Building · Learning · Shipping", "cls": "amber"}
    ]

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# 6. Navigation Bar
# Renders a sleek header logo similar to the original HTML nav bar
st.markdown(
    '''
    <div style="display: flex; justify-content: space-between; align-items: center; padding: 10px 0 20px 0; border-bottom: 1px solid var(--border); margin-bottom: 25px;">
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 16px; color: var(--indigo); font-weight: bold; letter-spacing: 0.5px;">varun<span style="color: var(--amber);">.dev</span></div>
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 11px; color: var(--muted); letter-spacing: 1px;">VISION_ARCHITECT</div>
    </div>
    ''',
    unsafe_allow_html=True
)

# App Navigation Tabs
tab_home, tab_projects, tab_hackathons, tab_skills, tab_chat, tab_contact = st.tabs([
    "Home", "Selected Builds", "Hackathon Track", "Technical Stack", "AI Chat Double", "Contact Hub"
])

# ── TAB: HOME ──
with tab_home:
    col_left, col_right = st.columns([6, 5], gap="large")
    
    with col_left:
        st.markdown('<div class="hero-eyebrow" style="font-family: \'JetBrains Mono\', monospace; font-size: 11px; color: var(--indigo); letter-spacing: 3px; text-transform: uppercase; margin-bottom: 16px; display: flex; align-items: center; gap: 10px;">Based in Bangalore, India</div>', unsafe_allow_html=True)
        st.markdown('<h1 style="font-size: clamp(38px, 6vw, 64px); line-height: 1.0; letter-spacing: -2px; font-weight: 700; margin-bottom: 10px;">Varun<span style="color: var(--indigo);">.</span><span style="display:block; color: var(--text); font-size: clamp(28px, 4vw, 44px); font-weight: normal; margin-top: 10px;">AI <em style="font-style: normal; background: linear-gradient(90deg, var(--amber), var(--indigo)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">Builder</em> &amp; Analyst</span></h1>', unsafe_allow_html=True)
        st.markdown(
            '<p style="font-size: 15px; color: var(--muted); max-width: 520px; line-height: 1.7; margin-top: 20px; margin-bottom: 30px;">'
            'Data Science Analyst at Definitive Healthcare · GSoC 2026 Contributor · '
            '10+ hackathon builder shipping agents, health-tech, and blockchain tools at the edge of what\'s possible.'
            '</p>',
            unsafe_allow_html=True
        )
        
        # Stats Band
        st.markdown('<div style="font-family: \'JetBrains Mono\', monospace; font-size: 11px; color: var(--indigo); letter-spacing: 2px; text-transform: uppercase; margin-bottom: 15px;">Key Metrics</div>', unsafe_allow_html=True)
        
        stats_html = '<div class="stats-container">'
        for stat in STATS:
            color_cls = stat["color"]
            stats_html += f'<div class="stat-box"><span class="stat-num {color_cls}">{stat["val"]}</span><span class="stat-label">{stat["lbl"]}</span></div>'
        stats_html += '</div>'
        st.markdown(stats_html, unsafe_allow_html=True)
        
    with col_right:
        # Terminal Container Header
        terminal_history_html = ""
        for line in st.session_state.terminal_history:
            p_text = line.get("prompt", "")
            text = line.get("text", "")
            cls = line.get("cls", "")
            
            if p_text:
                line_html = f'<div class="term-line"><span class="term-prompt">{p_text}</span><span class="term-out">{text}</span></div>'
            else:
                line_html = f'<div class="term-line"><span class="term-out {cls}">{text}</span></div>'
            terminal_history_html += line_html
        
        st.markdown(
            f'''
            <div class="terminal-window">
                <div class="term-bar">
                    <div class="term-dot r"></div>
                    <div class="term-dot y"></div>
                    <div class="term-dot g"></div>
                    <span class="term-title">vision_architect — zsh — 80×24</span>
                </div>
                <div class="term-body">
                    {terminal_history_html}
                    <div class="term-line"><span class="term-prompt">~$</span><span class="cursor"></span></div>
                </div>
            </div>
            ''',
            unsafe_allow_html=True
        )
        
        # Form to handle input
        with st.form(key="terminal_form", clear_on_submit=True):
            col_t1, col_t2 = st.columns([1, 12])
            with col_t1:
                st.markdown('<div style="font-family: \'JetBrains Mono\', monospace; color: var(--indigo); font-size: 14px; padding-top: 8px;">~$</div>', unsafe_allow_html=True)
            with col_t2:
                cmd_input = st.text_input("Terminal command input", label_visibility="collapsed", placeholder="type 'help' to see commands...")
            t_submit = st.form_submit_button("Run CLI")
            
        if t_submit and cmd_input:
            clean_cmd = cmd_input.strip()
            cmd_lower = clean_cmd.lower()
            
            # Append command to terminal history
            st.session_state.terminal_history.append({"prompt": "~$", "text": clean_cmd, "cls": "cmd"})
            
            # Process command
            if cmd_lower == "clear":
                st.session_state.terminal_history = []
            elif cmd_lower == "help":
                st.session_state.terminal_history.extend([
                    {"prompt": "", "text": "Available commands:", "cls": "muted"},
                    {"prompt": "", "text": "  whoami    - Display basic bio information", "cls": ""},
                    {"prompt": "", "text": "  projects  - List main portfolio projects", "cls": ""},
                    {"prompt": "", "text": "  skills    - List core skill categories", "cls": ""},
                    {"prompt": "", "text": "  contact   - Show Varun's contact details", "cls": ""},
                    {"prompt": "", "text": "  secret    - Reveal a hidden easter egg", "cls": "amber"},
                    {"prompt": "", "text": "  clear     - Clear the terminal screen", "cls": ""}
                ])
            elif cmd_lower == "whoami":
                st.session_state.terminal_history.extend([
                    {"prompt": "", "text": "Varun Sameeran Namavali — AI Builder & Analyst based in Bangalore, India.", "cls": "amber"},
                    {"prompt": "", "text": "Data Science Analyst at Definitive Healthcare. GSoC 2026 Contributor (CCExtractor).", "cls": ""},
                    {"prompt": "", "text": "Winner of GroundRun 1.0 & AWS AI for Bharat 2026. Top scorer in PromptWars (95.71%).", "cls": "emerald"}
                ])
            elif cmd_lower == "projects":
                st.session_state.terminal_history.extend([
                    {"prompt": "", "text": "Selected Builds:", "cls": "amber"},
                    {"prompt": "", "text": "  - QA Intelligence Pipeline [GroundRun 1.0 1st place]", "cls": ""},
                    {"prompt": "", "text": "  - VyaparIQ Medical [AWS AI for Bharat 2026 Winner]", "cls": ""},
                    {"prompt": "", "text": "  - Sentinel [AI Crypto Scam Detection on Solana]", "cls": ""},
                    {"prompt": "", "text": "  - SahiDawa Guardian [Health-Tech medication safety agent]", "cls": ""},
                    {"prompt": "", "text": "  - NirogPath [Offline Gemma 4 TB screening for rural areas]", "cls": ""},
                    {"prompt": "", "text": "Click on the 'Selected Builds' tab in the menu to explore interactively!", "cls": "muted"}
                ])
            elif cmd_lower == "skills":
                st.session_state.terminal_history.extend([
                    {"prompt": "", "text": "Core Stack:", "cls": "amber"},
                    {"prompt": "", "text": "  - AI & ML: Python, LLM/Agents, AWS Bedrock, Scikit-learn", "cls": ""},
                    {"prompt": "", "text": "  - Data & Cloud: Databricks, Snowflake, SQL, AWS S3/Lambda, GCP", "cls": ""},
                    {"prompt": "", "text": "  - Dev & Infra: Flutter/Dart, FastAPI, Docker, Solana/Web3, Vercel/Render", "cls": ""},
                    {"prompt": "", "text": "Navigate to the 'Technical Stack' tab for progress bars!", "cls": "muted"}
                ])
            elif cmd_lower == "contact":
                st.session_state.terminal_history.extend([
                    {"prompt": "", "text": "Contact Details:", "cls": "amber"},
                    {"prompt": "", "text": "  Email: varunnamavali@gmail.com", "cls": "emerald"},
                    {"prompt": "", "text": "  GitHub: github.com/Varvyju", "cls": ""},
                    {"prompt": "", "text": "  LinkedIn: linkedin.com/in/varun-namavali", "cls": ""},
                    {"prompt": "", "text": "Feel free to drop a message in the 'Contact Hub' tab!", "cls": "muted"}
                ])
            elif cmd_lower == "secret":
                st.session_state.terminal_history.extend([
                    {"prompt": "", "text": "🔓 SECRET DEPLOYED!", "cls": "amber"},
                    {"prompt": "", "text": "   \"Why do neural networks make bad detectives?\"", "cls": "muted"},
                    {"prompt": "", "text": "   \"Because they always jump to conclusions and overfit the evidence!\"", "cls": "emerald"},
                    {"prompt": "", "text": "Keep building at the edge of what's possible! 🚀", "cls": "amber"}
                ])
            else:
                st.session_state.terminal_history.extend([
                    {"prompt": "", "text": f"command not found: {clean_cmd}", "cls": "rose"},
                    {"prompt": "", "text": "type 'help' to see list of available commands.", "cls": "muted"}
                ])
            
            st.rerun()

# ── TAB: SELECTED BUILDS ──
with tab_projects:
    st.markdown(
        '''
        <div class="custom-header">
            <span class="custom-num">01</span>
            <h2 class="custom-title">Selected Builds</h2>
            <div class="custom-line"></div>
        </div>
        ''',
        unsafe_allow_html=True
    )
    
    # Search and Filter Layout
    col_f1, col_f2 = st.columns([1, 2], gap="medium")
    with col_f1:
        search_query = st.text_input("🔍 Search builds...", placeholder="Search title or tag...")
    with col_f2:
        categories = ["All", "AI & Agents", "Web3 & Blockchain", "Health-Tech", "Open Source"]
        # Use segmented control if available (Streamlit >= 1.40), otherwise horizontal radio buttons
        if hasattr(st, "segmented_control"):
            selected_cat = st.segmented_control("Filter by category", options=categories, default="All")
        else:
            selected_cat = st.radio("Filter by category", options=categories, horizontal=True)
        if not selected_cat:
            selected_cat = "All"
            
    # Filter Projects List
    filtered_projs = []
    for proj in PROJECTS:
        # Category Filter
        if selected_cat != "All" and proj["category"] != selected_cat:
            continue
            
        # Search Filter
        if search_query:
            q = search_query.lower()
            text_match = q in proj["title"].lower() or q in proj["desc"].lower()
            tag_match = any(q in t.lower() for t in proj["tags"])
            if not (text_match or tag_match):
                continue
                
        filtered_projs.append(proj)
        
    if not filtered_projs:
        st.info("No projects match your filter/search. Try something else!")
    else:
        # Display Grid (2 Columns)
        col_grid1, col_grid2 = st.columns(2, gap="medium")
        for i, proj in enumerate(filtered_projs):
            card_html = render_project_card(proj)
            if i % 2 == 0:
                with col_grid1:
                    st.markdown(card_html, unsafe_allow_html=True)
            else:
                with col_grid2:
                    st.markdown(card_html, unsafe_allow_html=True)

# ── TAB: HACKATHON TRACK ──
with tab_hackathons:
    st.markdown(
        '''
        <div class="custom-header">
            <span class="custom-num">02</span>
            <h2 class="custom-title">Hackathon Track Record</h2>
            <div class="custom-line"></div>
        </div>
        ''',
        unsafe_allow_html=True
    )
    
    # Filter by result status
    col_h1, col_h2 = st.columns([1, 2])
    with col_h1:
        hack_filter = st.selectbox("Show results:", ["All", "Winners / Top Places", "Submitted / Deployed"])
        
    for hack in HACKATHONS:
        # Filtering logic
        res = hack["result"].lower()
        if hack_filter == "Winners / Top Places":
            if not ("1st" in res or "winner" in res or "95.71%" in res or "runner" in res):
                continue
        elif hack_filter == "Submitted / Deployed":
            if ("1st" in res or "winner" in res or "95.71%" in res or "runner" in res):
                continue
                
        # Render hackathon timeline item
        st.markdown(render_hack_item(hack), unsafe_allow_html=True)

# ── TAB: TECHNICAL STACK ──
with tab_skills:
    st.markdown(
        '''
        <div class="custom-header">
            <span class="custom-num">03</span>
            <h2 class="custom-title">Technical Stack</h2>
            <div class="custom-line"></div>
        </div>
        ''',
        unsafe_allow_html=True
    )
    
    col_stack1, col_stack2, col_stack3 = st.columns(3, gap="large")
    
    with col_stack1:
        st.markdown(render_skill_group("// AI & ML", SKILLS_AI), unsafe_allow_html=True)
        
    with col_stack2:
        st.markdown(render_skill_group("// Data & Cloud", SKILLS_DATA), unsafe_allow_html=True)
        
    with col_stack3:
        st.markdown(render_skill_group("// Dev & Infra", SKILLS_DEV), unsafe_allow_html=True)

# ── TAB: AI CHAT DOUBLE ──
with tab_chat:
    st.markdown(
        '''
        <div class="custom-header">
            <span class="custom-num">04</span>
            <h2 class="custom-title">Chat with Varun's AI Double</h2>
            <div class="custom-line"></div>
        </div>
        ''',
        unsafe_allow_html=True
    )
    
    # Check if Gemini API Key is present
    api_configured = (os.environ.get("GEMINI_API_KEY") is not None) or (os.environ.get("GOOGLE_API_KEY") is not None)
    if not api_configured:
        st.warning("⚠️ GEMINI_API_KEY environment variable is not configured. Running AI Chat Double in offline mock mode.")
        
    # Chat conversation reset button
    col_chat_title, col_chat_clear = st.columns([4, 1])
    with col_chat_clear:
        if st.button("Clear Conversation", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()
            
    # Render chat messages
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
    # Input field
    if user_prompt := st.chat_input("Ask Varun's AI Double anything... (e.g., 'What did you build for AWS Bharat?')"):
        # Display user message
        with st.chat_message("user"):
            st.markdown(user_prompt)
        st.session_state.chat_history.append({"role": "user", "content": user_prompt})
        
        # Display assistant thinking & response
        with st.chat_message("assistant"):
            with st.spinner("Writing response..."):
                # Extract history (excluding the one we just added)
                api_history = []
                for h in st.session_state.chat_history[:-1]:
                    api_history.append((h["role"], h["content"]))
                    
                response_text = ask_ai_double(user_prompt, api_history)
                st.markdown(response_text)
                
        st.session_state.chat_history.append({"role": "assistant", "content": response_text})
        st.rerun()

# ── TAB: CONTACT HUB ──
with tab_contact:
    st.markdown(
        '''
        <div class="custom-header">
            <span class="custom-num">05</span>
            <h2 class="custom-title">Contact Hub</h2>
            <div class="custom-line"></div>
        </div>
        ''',
        unsafe_allow_html=True
    )
    
    col_c1, col_c2 = st.columns([1, 1], gap="large")
    
    with col_c1:
        st.markdown('<h2 style="font-size: clamp(24px, 3vw, 36px); font-weight: 700; margin-bottom: 12px; line-height: 1.1;">Let\'s build <br><span style="background: linear-gradient(90deg, var(--indigo), var(--amber)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">something real.</span></h2>', unsafe_allow_html=True)
        st.markdown(
            '<p style="font-size: 14px; color: var(--muted); line-height: 1.7; max-width: 380px; margin-bottom: 25px;">'
            'Open to collaborations, hackathons, freelance data/AI projects, and speaking at community events. '
            'Currently based in Bangalore — let\'s talk.'
            '</p>',
            unsafe_allow_html=True
        )
        
        # Info Cards (replacing left contact buttons)
        st.markdown(
            '''
            <div class="info-card">
                <div class="info-card-label">Current Role</div>
                <div class="info-card-val">Data Science Analyst</div>
                <div class="info-card-sub">Definitive Healthcare (Analytical Wizards) · Bengaluru</div>
            </div>
            <div class="info-card">
                <div class="info-card-label">Open Source</div>
                <div class="info-card-val">GSoC 2026 Contributor</div>
                <div class="info-card-sub">CCExtractor · Ultimate Alarm Clock III (Flutter/Dart)</div>
            </div>
            <div class="info-card">
                <div class="info-card-label">Hackathon Handle</div>
                <div class="info-card-val">Vision_Architect</div>
                <div class="info-card-sub">10+ events · 1 national win · 95.71% top score</div>
            </div>
            ''',
            unsafe_allow_html=True
        )
        
    with col_c2:
        st.markdown("### Drop Me a Line")
        with st.form(key="contact_form"):
            c_name = st.text_input("Name", placeholder="Your name...")
            c_email = st.text_input("Email", placeholder="Your email address...")
            c_subject = st.text_input("Subject", placeholder="What is this regarding?")
            c_message = st.text_area("Message", placeholder="Write your message here...", height=150)
            
            c_submit = st.form_submit_button("Send Message")
            
        if c_submit:
            if not c_name or not c_email or not c_message:
                st.error("Please provide your Name, Email, and Message.")
            else:
                save_message(c_name, c_email, c_subject, c_message)
                st.success("🎉 Your message has been saved successfully! Varun will get back to you soon.")

# 7. Footer
st.markdown(
    '''
    <div style="margin-top: 60px; border-top: 1px solid var(--border); padding-top: 20px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;">
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 11px; color: var(--muted);">© 2026 Varun Sameeran Namavali — Vision_Architect</div>
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 11px; color: var(--emerald); display: flex; align-items: center; gap: 8px;">
            <div style="width: 6px; height: 6px; border-radius: 50%; background: var(--emerald); animation: pulse 1.4s ease-in-out infinite;"></div>
            Building in Bangalore
        </div>
    </div>
    <style>
    @keyframes pulse { 0%,100%{opacity:1;transform:scale(1)} 50%{opacity:0.4;transform:scale(0.6)} }
    </style>
    ''',
    unsafe_allow_html=True
)
