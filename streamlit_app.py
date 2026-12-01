from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
import base64
import html
import mimetypes
import streamlit as st
from supabase import create_client

st.set_page_config(page_title="Travel Terra", page_icon="🏨", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
:root { --navy:#102a43; --blue:#1473e6; --light:#f5f8fc; --muted:#66788a; --green:#16825d; --red:#c94141; }
[data-testid="stAppViewContainer"] { background:#f7f9fc; }
[data-testid="stHeader"] { background:rgba(0,0,0,0); }
.block-container { max-width:100%; padding:1rem 2.5rem 4rem; }
.sf-hero { background:linear-gradient(135deg,#102a43 0%,#1769aa 65%,#1f8ac0 100%); color:white; border-radius:24px; padding:34px 38px; margin-bottom:24px; box-shadow:0 16px 35px rgba(16,42,67,.13); }
.sf-hero h1 { margin:0; font-size:2.4rem; color:white; }
.sf-hero p { margin:.55rem 0 0; color:#e8f3ff; font-size:1.05rem; }
.sf-card { background:white; border:1px solid #e4eaf1; border-radius:18px; padding:20px 22px; margin:8px 0 14px; box-shadow:0 5px 18px rgba(16,42,67,.05); min-height:180px; }
.sf-card h3 { color:#102a43; margin:0 0 7px; }
.sf-chip { display:inline-block; padding:4px 9px; border-radius:99px; background:#eef6ff; color:#1668a8; font-size:.82rem; font-weight:700; margin-right:5px; }
.sf-price { font-size:1.55rem; font-weight:800; color:#102a43; margin-top:8px; }
.sf-muted { color:#66788a; }
.sf-status-ok { display:inline-block; background:#e8f6f0; color:#157355; border-radius:99px; padding:4px 10px; font-size:.8rem; font-weight:800; }
.sf-status-cancel { display:inline-block; background:#fdeeee; color:#ad3030; border-radius:99px; padding:4px 10px; font-size:.8rem; font-weight:800; }
div[data-testid="stForm"] { background:white; border:1px solid #e2e8f0; padding:22px; border-radius:18px; box-shadow:0 5px 18px rgba(16,42,67,.05); }
.stButton > button, .stFormSubmitButton > button { border-radius:10px; min-height:42px; font-weight:700; }
.stButton > button[kind="primary"], .stFormSubmitButton > button[kind="primary"] { background:#1473e6; border-color:#1473e6; }
[data-testid="stSidebar"] { background:#102a43; }
[data-testid="stSidebar"] * { color:#f3f7fb; }
[data-testid="stSidebar"] [role="radiogroup"] label { padding:.35rem 0; }
[data-testid="stSidebar"] button { color:#102a43 !important; }

  /* Full-screen Travel Terra auth experience */
  .auth-bg { position:absolute; inset:0; border-radius:24px; overflow:hidden; background:#102a43; }
  .auth-bg img { width:100%; height:100%; object-fit:cover; display:block; }
  .auth-overlay { position:absolute; inset:0; z-index:1; background:linear-gradient(90deg,rgba(7,20,30,.24) 0%,rgba(7,20,30,.08) 48%,rgba(7,20,30,.22) 100%),linear-gradient(180deg,rgba(7,20,30,.34) 0%,rgba(7,20,30,.02) 40%,rgba(7,20,30,.18) 100%); }
  .auth-brand { position:absolute; top:34px; left:42px; z-index:2; color:#fff; text-shadow:0 2px 10px rgba(0,0,0,.45); }
  .auth-brand h1 { margin:0 !important; padding:0 !important; color:#fff !important; font-size:3rem !important; line-height:1.02 !important; font-weight:800 !important; letter-spacing:-.035em; }
  .auth-brand p { margin:.45rem 0 0 !important; padding:0 !important; color:#fff !important; font-size:1.18rem !important; font-weight:500; }
  .auth-stage { position:relative; min-height:790px; border-radius:24px; overflow:hidden; box-shadow:0 18px 45px rgba(16,42,67,.18); padding:48px; box-sizing:border-box; }
  .auth-spacer { min-height:1px; }
  .auth-form-title { color:#102a43;font-size:1.75rem;font-weight:800;margin:0 0 .2rem; }
  .auth-form-subtitle { color:#66788a;margin:0 0 .8rem; }
  div[data-testid="stForm"] { background:rgba(255,255,255,.96); backdrop-filter:blur(4px); border:1px solid rgba(255,255,255,.85); padding:22px; border-radius:18px; box-shadow:0 12px 32px rgba(16,42,67,.18); }
  .auth-panel-marker + div [data-testid="stTabs"] { background:rgba(255,255,255,.94); border-radius:22px; padding:20px 22px 24px; box-shadow:0 16px 38px rgba(16,42,67,.22); }
  @media(max-width:900px){ .auth-stage{min-height:860px;padding:24px}.auth-brand{top:24px;left:26px}.auth-brand h1{font-size:2.25rem !important}.auth-brand p{font-size:1rem !important} }


/* Logged-in Travel Terra website */
[data-testid="stSidebar"]{display:none!important}.site-nav{background:rgba(255,255,255,.97);border:1px solid #e3e8ee;border-radius:16px;padding:8px 14px;margin:0 0 16px;box-shadow:0 6px 20px rgba(16,42,67,.08)}
.site-brand{font-size:1.55rem;font-weight:850;color:#102a43;letter-spacing:-.035em;line-height:46px;white-space:nowrap}.site-user{font-size:.82rem;color:#66788a;text-align:right;line-height:46px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nav-button div[data-testid="stButton"] button{min-height:44px!important;border-radius:9px!important;border:1px solid transparent!important;background:transparent!important;color:#425466!important;box-shadow:none!important;padding:.35rem .7rem!important;white-space:nowrap!important}.nav-button div[data-testid="stButton"] button:hover{background:#fff0f2!important;color:#b51f34!important}.nav-active div[data-testid="stButton"] button{background:#c94151!important;color:#fff!important;border-color:#c94151!important}.nav-active div[data-testid="stButton"] button p{color:#fff!important}.nav-signout div[data-testid="stButton"] button{border:1px solid #d6dde5!important;background:#fff!important;color:#102a43!important}
.site-banner{position:relative;height:310px;border-radius:22px;overflow:hidden;margin:0 0 22px;box-shadow:0 12px 30px rgba(16,42,67,.14)}.site-banner img{width:100%;height:100%;object-fit:cover;display:block}.site-banner-overlay{position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,24,36,.72) 0%,rgba(8,24,36,.28) 52%,rgba(8,24,36,.06) 100%)}.site-banner-copy{position:absolute;left:42px;top:50%;transform:translateY(-50%);z-index:2;color:#fff;max-width:620px;text-shadow:0 2px 8px rgba(0,0,0,.35)}.site-banner-copy h1{margin:0!important;padding:0!important;color:#fff!important;font-size:2.7rem!important;line-height:1.04!important}.site-banner-copy p{margin:.65rem 0 0!important;color:#fff!important;font-size:1.18rem!important}.profile-card{background:#fff;border:1px solid #e3e8ee;border-radius:18px;padding:24px;box-shadow:0 6px 20px rgba(16,42,67,.06)}
@media(max-width:900px){.site-brand{font-size:1.25rem}.site-user{display:none}.site-banner{height:250px}.site-banner-copy{left:24px;right:24px}.site-banner-copy h1{font-size:2rem!important}.nav-button div[data-testid="stButton"] button{font-size:.82rem!important;padding:.25rem!important}}


/* Hotel catalog cards */
.hotel-card{background:#fff;border:1px solid #e3e8ee;border-radius:18px;overflow:hidden;box-shadow:0 7px 22px rgba(16,42,67,.08);margin:0 0 10px;min-height:475px}
.hotel-photo{width:100%;height:230px;object-fit:cover;display:block;background:#e9eef4}.hotel-body{padding:16px 18px 14px}.hotel-topline{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:7px}.hotel-area{display:inline-block;padding:4px 9px;border-radius:99px;background:#eef6ff;color:#1668a8;font-size:.78rem;font-weight:750}.hotel-stars{color:#d79b20;font-size:.92rem;white-space:nowrap}.hotel-card h3{color:#102a43;font-size:1.18rem;margin:0 0 6px;line-height:1.2}.hotel-description{color:#66788a;font-size:.9rem;line-height:1.45;min-height:58px;margin:0 0 10px}.hotel-price-row{display:flex;align-items:baseline;gap:5px}.hotel-price{font-size:1.55rem;font-weight:850;color:#102a43}.hotel-night{font-size:.82rem;color:#66788a}.hotel-missing{height:230px;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#eaf0f5,#dfe8ef);color:#66788a;font-size:.85rem;text-align:center;padding:12px}.hotel-filter{background:#fff;border:1px solid #e3e8ee;border-radius:16px;padding:16px 18px 5px;margin:12px 0 20px;box-shadow:0 5px 16px rgba(16,42,67,.05)}
@media(max-width:900px){.hotel-photo,.hotel-missing{height:210px}.hotel-card{min-height:440px}}

</style>
""", unsafe_allow_html=True)

@st.cache_resource
def get_supabase():
    return create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])

supabase = get_supabase()

DEFAULTS = {"user": None, "profile": None, "page": "Search hotels", "selected_hotel_id": None}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v


def safe(v):
    return html.escape(str(v or ""))


def load_profile():
    if not st.session_state.user:
        st.session_state.profile = None
        return None
    r = supabase.table("customers").select("*").eq("auth_user_id", st.session_state.user.id).maybe_single().execute()
    st.session_state.profile = r.data
    return r.data


@st.cache_data(ttl=60)
def get_hotels():
    return supabase.table("hotels").select("*").order("hotel_name").execute().data or []


def get_bookings():
    """Load the signed-in user's bookings, then attach hotel details locally.

    We deliberately use two simple queries instead of a nested PostgREST relationship
    query. This is more robust with the RLS/GRANT setup used by this learning app.
    """
    if not st.session_state.profile:
        return []

    booking_rows = (
        supabase.table("bookings")
        .select("booking_id,customer_id,hotel_id,check_in,check_out,guests,total_price,status,created_at")
        .eq("customer_id", st.session_state.profile["customer_id"])
        .order("created_at", desc=True)
        .execute()
        .data
        or []
    )

    hotel_lookup = {h["hotel_id"]: h for h in get_hotels()}
    for booking in booking_rows:
        booking["hotels"] = hotel_lookup.get(booking["hotel_id"], {})

    return booking_rows


def go_to_booking(hotel_id):
    # Callback executes before Streamlit reruns, which fixes the occasional dead-looking Book click.
    st.session_state.selected_hotel_id = int(hotel_id)
    st.session_state.page = "Book hotel"


def logout():
    try:
        supabase.auth.sign_out()
    except Exception:
        pass
    for k, v in DEFAULTS.items():
        st.session_state[k] = v
    st.rerun()


def hero(title, subtitle):
    st.markdown(f'<div class="sf-hero"><h1>{safe(title)}</h1><p>{safe(subtitle)}</p></div>', unsafe_allow_html=True)


def image_data_uri(image_stem="pic0"):
    image_dir = Path(__file__).resolve().parent / "images"
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        image_path = image_dir / f"{image_stem}{ext}"
        if image_path.exists():
            mime = mimetypes.guess_type(image_path.name)[0] or "image/jpeg"
            encoded = base64.b64encode(image_path.read_bytes()).decode("ascii")
            return f"data:{mime};base64,{encoded}"
    return None



st.markdown("""
<style>
/* Final auth stacking fix: background never captures input; right panel floats above it. */
.auth-bg,.auth-overlay,.auth-brand{pointer-events:none !important;}
.auth-bg{z-index:0 !important;}
.auth-overlay{z-index:1 !important;}
.auth-brand{z-index:2 !important;}
/* The native Streamlit row that is pulled over the background must be in front. */
div[data-testid="stHorizontalBlock"]:has(.auth-panel-marker){position:relative !important;z-index:20 !important;}
/* Right column becomes one translucent light-gray rounded panel. */
div[data-testid="stColumn"]:has(.auth-panel-marker){
  position:relative !important;z-index:25 !important;
  background:rgba(235,238,240,.50) !important;
  backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);
  border:1px solid rgba(255,255,255,.58) !important;
  border-radius:24px !important;
  padding:26px 30px 30px !important;
  margin-right:28px !important;
  box-shadow:0 18px 44px rgba(16,42,67,.25) !important;
  overflow:visible !important;
}
div[data-testid="stColumn"]:has(.auth-panel-marker) [data-testid="stTabs"]{
  position:relative !important;z-index:30 !important;background:transparent !important;
  box-shadow:none !important;padding:0 !important;border-radius:0 !important;
}
div[data-testid="stColumn"]:has(.auth-panel-marker) div[data-testid="stForm"]{
  position:relative !important;z-index:35 !important;
  background:rgba(255,255,255,.72) !important;
  border:1px solid rgba(255,255,255,.72) !important;
  border-radius:18px !important;box-shadow:0 8px 22px rgba(16,42,67,.12) !important;
}
div[data-testid="stColumn"]:has(.auth-panel-marker) input,
div[data-testid="stColumn"]:has(.auth-panel-marker) button{position:relative !important;z-index:40 !important;pointer-events:auto !important;}
@media(max-width:900px){div[data-testid="stColumn"]:has(.auth-panel-marker){margin-right:0 !important;padding:20px !important}}
</style>
""",unsafe_allow_html=True)


st.markdown("""
<style>
/* Larger Travel Terra branding */
.auth-brand h1{font-size:4.5rem !important;line-height:.98 !important;letter-spacing:-.045em !important;}
.auth-brand p{font-size:1.25rem !important;margin-top:.55rem !important;}
@media(max-width:1200px){.auth-brand h1{font-size:3.8rem !important;}}
@media(max-width:900px){.auth-brand h1{font-size:2.8rem !important;}.auth-brand p{font-size:1.05rem !important;}}
</style>
""",unsafe_allow_html=True)

def hotel_image_data_uri(hotel_id):
    """Load hotel_1, hotel_2, ... from the repository images folder."""
    image_dir = Path(__file__).resolve().parent / "images"
    stem = f"hotel_{int(hotel_id)}"
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        image_path = image_dir / f"{stem}{ext}"
        if image_path.exists():
            mime = mimetypes.guess_type(image_path.name)[0] or "image/jpeg"
            encoded = base64.b64encode(image_path.read_bytes()).decode("ascii")
            return f"data:{mime};base64,{encoded}"
    return None


def auth_page():
    image_uri = image_data_uri("pic0")
    if not image_uri:
        st.error("Image not found. Add pic0.jpg, pic0.jpeg, pic0.png, or pic0.webp inside the images folder.")
        return

    # Full landscape background. The following negative-margin layer keeps native Streamlit forms interactive above it.
    st.markdown(f"""
    <div style="position:relative;height:790px;border-radius:24px;overflow:hidden;box-shadow:0 18px 45px rgba(16,42,67,.18);">
        <div class="auth-bg"><img src="{image_uri}" alt="Travel Terra stay in Greece"><div class="auth-overlay"></div></div>
        <div class="auth-brand"><h1>Travel Terra</h1><p>Find a simple stay in Greece</p></div>
    </div>
    <div style="height:0;margin-top:-730px;"></div>
    """, unsafe_allow_html=True)

    left_space, right, edge_space = st.columns([1.20, 0.92, 0.06], gap="medium", vertical_alignment="top")
    with left_space:
        st.markdown('<div style="height:650px"></div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div style="height:62px"></div>', unsafe_allow_html=True)
        st.markdown('<div class="auth-panel-marker"></div>', unsafe_allow_html=True)
        st.markdown('<div class="auth-form-title" style="color:white;text-shadow:0 2px 8px rgba(0,0,0,.45)">Welcome to Travel Terra</div><div class="auth-form-subtitle" style="color:white;text-shadow:0 2px 8px rgba(0,0,0,.45)">Sign in to book and manage your stays.</div>', unsafe_allow_html=True)
        login, register = st.tabs(["Sign in", "Create account"])
        with login:
            st.write("### Welcome back")
            with st.form("login_form"):
                email = st.text_input("Email", placeholder="name@example.com")
                password = st.text_input("Password", type="password")
                submit = st.form_submit_button("Sign in", type="primary", use_container_width=True)
            if submit:
                try:
                    r = supabase.auth.sign_in_with_password({"email": email.strip().lower(), "password": password})
                    st.session_state.user = r.user
                    load_profile(); st.rerun()
                except Exception:
                    st.error("Sign-in failed. Check your email and password.")
        with register:
            st.write("### Create your Travel Terra account")
            with st.form("register_form"):
                c1,c2=st.columns(2); first=c1.text_input("First name"); last=c2.text_input("Last name")
                country=st.text_input("Country",value="Greece"); email=st.text_input("Email",key="register_email")
                password=st.text_input("Password",type="password",key="register_password"); confirm=st.text_input("Confirm password",type="password")
                submit=st.form_submit_button("Create account",type="primary",use_container_width=True)
            if submit:
                if not all([first.strip(),last.strip(),country.strip(),email.strip(),password,confirm]): st.error("Complete all fields.")
                elif password != confirm: st.error("Passwords do not match.")
                elif len(password) < 6: st.error("Password must contain at least 6 characters.")
                else:
                    try:
                        r=supabase.auth.sign_up({"email":email.strip().lower(),"password":password,"options":{"data":{"first_name":first.strip(),"last_name":last.strip(),"country":country.strip()}}})
                        if r.session:
                            st.session_state.user=r.user; load_profile(); st.rerun()
                        else: st.success("Account created. Confirm your email if requested, then sign in.")
                    except Exception as e:
                        st.error("Account creation failed."); st.caption(str(e))

def search_page():
    st.markdown("## Find your stay")
    st.caption("Browse available stays across Athens and complete your booking in a few steps.")
    hs = get_hotels()
    if not hs:
        st.warning("No hotels found in the database.")
        return
    areas = sorted({h["area"] for h in hs if h.get("area")})
    st.markdown('<div class="hotel-filter">', unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1.4, 1, 1])
    q = c1.text_input("Hotel or area", placeholder="Try Plaka or Acropolis")
    area = c2.selectbox("Area", ["All areas"] + areas)
    highest = max(int(float(h["price_per_night"])) for h in hs)
    max_price = c3.slider("Maximum nightly price", 50, max(350, highest), max(350, highest), 10, format="€%d")
    st.markdown('</div>', unsafe_allow_html=True)
    needle = q.strip().lower()
    shown = [h for h in hs if (not needle or needle in h["hotel_name"].lower() or needle in h["area"].lower())
             and (area == "All areas" or h["area"] == area) and float(h["price_per_night"]) <= max_price]
    st.write(f"### {len(shown)} stays found")
    if not shown:
        st.info("No stays match the current filters.")
        return
    for row_start in range(0, len(shown), 3):
        cols = st.columns(3, gap="large")
        for offset, h in enumerate(shown[row_start:row_start + 3]):
            with cols[offset]:
                image_uri = hotel_image_data_uri(h["hotel_id"])
                if image_uri:
                    image_html = f'<img class="hotel-photo" src="{image_uri}" alt="{safe(h["hotel_name"])}">'
                else:
                    image_html = '<div class="hotel-missing">Travel Terra<br>Photo coming soon</div>'
                description = safe(h.get("description") or "A comfortable stay in Athens.")
                stars = "★" * int(h["stars"])
                price = f'{float(h["price_per_night"]):,.0f}'
                card = (
                    f'<div class="hotel-card">{image_html}<div class="hotel-body">'
                    f'<div class="hotel-topline"><span class="hotel-area">{safe(h["area"])}</span>'
                    f'<span class="hotel-stars">{stars}</span></div>'
                    f'<h3>{safe(h["hotel_name"])}</h3><p class="hotel-description">{description}</p>'
                    f'<div class="hotel-price-row"><span class="hotel-price">€{price}</span>'
                    f'<span class="hotel-night">/ night</span></div></div></div>'
                )
                st.markdown(card, unsafe_allow_html=True)
                st.button("View & book", key=f"book_{h['hotel_id']}", type="primary", use_container_width=True,
                          on_click=go_to_booking, args=(h["hotel_id"],))
        st.write("")


def booking_page():
    st.markdown("## Complete your booking")
    st.caption("Choose the hotel, dates and number of guests. Travel Terra calculates the booking total automatically.")
    hs = get_hotels()
    ids = [h["hotel_id"] for h in hs]
    if not ids:
        st.warning("No hotels available.")
        return
    idx = ids.index(st.session_state.selected_hotel_id) if st.session_state.selected_hotel_id in ids else 0
    hid = st.selectbox("Hotel", ids, index=idx,
                       format_func=lambda x: next(f"{h['hotel_name']} · {h['area']} · €{float(h['price_per_night']):,.0f}/night" for h in hs if h['hotel_id'] == x))
    h = next(h for h in hs if h["hotel_id"] == hid)
    booking_image_uri = hotel_image_data_uri(hid)
    if booking_image_uri:
        st.image(booking_image_uri, use_container_width=True)
    st.markdown(f"""<div class="sf-card"><span class="sf-chip">{safe(h['area'])}</span><span class="sf-chip">{'★' * int(h['stars'])}</span>
    <h3>{safe(h['hotel_name'])}</h3><p>{safe(h.get('description'))}</p><div class="sf-price">€{float(h['price_per_night']):,.2f} <span class="sf-muted" style="font-size:.9rem;font-weight:500">/ night</span></div></div>""", unsafe_allow_html=True)
    with st.form("booking_form"):
        c1, c2, c3 = st.columns(3)
        checkin = c1.date_input("Check-in", date.today() + timedelta(days=1), min_value=date.today())
        checkout = c2.date_input("Check-out", date.today() + timedelta(days=3), min_value=date.today() + timedelta(days=1))
        guests = c3.number_input("Guests", min_value=1, max_value=10, value=2, step=1)
        nights = max((checkout - checkin).days, 0)
        total = Decimal(str(h["price_per_night"])) * nights
        st.info(f"**Booking summary:** {nights} night{'s' if nights != 1 else ''} × €{float(h['price_per_night']):,.2f} = **€{float(total):,.2f}**")
        submit = st.form_submit_button("Confirm booking", type="primary", use_container_width=True)
    if submit:
        if checkout <= checkin:
            st.error("Check-out must be after check-in.")
        else:
            try:
                supabase.table("bookings").insert({"customer_id": st.session_state.profile["customer_id"], "hotel_id": hid,
                    "check_in": checkin.isoformat(), "check_out": checkout.isoformat(), "guests": int(guests),
                    "total_price": float(total), "status": "confirmed"}).execute()
                st.session_state.selected_hotel_id = None
                st.success(f"Booking confirmed at {h['hotel_name']} for €{float(total):,.2f}.")
                st.balloons()
            except Exception as e:
                st.error("Booking failed.")
                st.caption(str(e))


def bookings_page():
    st.markdown("## My bookings")
    st.caption("Review your upcoming, completed and cancelled stays.")
    bs = get_bookings()
    if not bs:
        st.info("You have no bookings yet. Visit Search hotels to create your first one.")
        return
    active = sum(1 for b in bs if b["status"] == "confirmed")
    cancelled = sum(1 for b in bs if b["status"] == "cancelled")
    c1, c2, c3 = st.columns(3)
    c1.metric("Bookings", len(bs)); c2.metric("Confirmed", active); c3.metric("Cancelled", cancelled)
    st.write("")
    for b in bs:
        h = b.get("hotels") or {}
        status_html = '<span class="sf-status-ok">CONFIRMED</span>' if b["status"] == "confirmed" else '<span class="sf-status-cancel">CANCELLED</span>'
        a, c = st.columns([4, 1.1], vertical_alignment="center")
        with a:
            st.markdown(f"""<div class="sf-card">{status_html}<h3>{safe(h.get('hotel_name','Hotel'))}</h3>
            <p class="sf-muted">📍 {safe(h.get('area','Athens'))}, Athens</p>
            <p><b>{safe(b['check_in'])}</b> → <b>{safe(b['check_out'])}</b> &nbsp; · &nbsp; {int(b['guests'])} guest{'s' if int(b['guests']) != 1 else ''}</p>
            <div class="sf-price">€{float(b['total_price']):,.2f}</div></div>""", unsafe_allow_html=True)
        with c:
            if b["status"] == "confirmed" and date.fromisoformat(b["check_in"]) > date.today():
                if st.button("Cancel booking", key=f"cancel_{b['booking_id']}", use_container_width=True):
                    try:
                        supabase.table("bookings").update({"status": "cancelled"}).eq("booking_id", b["booking_id"]).eq("customer_id", st.session_state.profile["customer_id"]).execute()
                        st.success("Booking cancelled.")
                        st.rerun()
                    except Exception as e:
                        st.error("Cancellation failed."); st.caption(str(e))


def reviews_page():
    st.markdown("## Share your stay")
    st.caption("Reviews become available after a confirmed stay's check-out date.")
    reviewed = supabase.table("reviews").select("booking_id").eq("customer_id", st.session_state.profile["customer_id"]).execute().data or []
    reviewed_ids = {x["booking_id"] for x in reviewed}
    eligible = [b for b in get_bookings() if b["status"] == "confirmed" and date.fromisoformat(b["check_out"]) <= date.today() and b["booking_id"] not in reviewed_ids]
    if not eligible:
        st.info("No completed, unreviewed stays are available yet.")
        return
    bid = st.selectbox("Completed stay", [b["booking_id"] for b in eligible],
                       format_func=lambda x: next(f"{(b.get('hotels') or {}).get('hotel_name','Hotel')} · {b['check_in']} to {b['check_out']}" for b in eligible if b['booking_id'] == x))
    b = next(b for b in eligible if b["booking_id"] == bid)
    with st.form("review_form"):
        rating = st.slider("Rating", 1, 5, 5)
        comment = st.text_area("Your review", placeholder="What was good about the stay?", max_chars=1000)
        submit = st.form_submit_button("Submit review", type="primary", use_container_width=True)
    if submit:
        if not comment.strip():
            st.error("Please write a short review.")
        else:
            try:
                supabase.table("reviews").insert({"customer_id": st.session_state.profile["customer_id"], "hotel_id": b["hotel_id"],
                    "booking_id": b["booking_id"], "rating": int(rating), "comment": comment.strip()}).execute()
                st.success("Review submitted. Thank you!"); st.rerun()
            except Exception as e:
                st.error("Review submission failed."); st.caption(str(e))


def set_page(page_name):
    st.session_state.page = page_name


def website_header():
    profile = st.session_state.profile or {}
    active = st.session_state.page
    brand, n1, n2, n3, n4, user_col, out = st.columns([1.55, .88, .92, .76, .78, 1.15, .72], gap="small", vertical_alignment="center")
    with brand:
        st.markdown('<div class="site-brand">Travel Terra</div>', unsafe_allow_html=True)
    items = [(n1,"Search stays","Search hotels"),(n2,"My bookings","My bookings"),(n3,"Reviews","Leave a review"),(n4,"Profile","Profile")]
    for col,label,target in items:
        with col:
            wrapper = "nav-active" if active == target else "nav-button"
            st.markdown(f'<div class="{wrapper}">', unsafe_allow_html=True)
            st.button(label,key=f"topnav_{target}",use_container_width=True,on_click=set_page,args=(target,))
            st.markdown('</div>', unsafe_allow_html=True)
    with user_col:
        first = safe(profile.get("first_name","Guest"))
        st.markdown(f'<div class="site-user">Hello, {first}</div>', unsafe_allow_html=True)
    with out:
        st.markdown('<div class="nav-signout">', unsafe_allow_html=True)
        st.button("Sign out",key="top_signout",use_container_width=True,on_click=logout)
        st.markdown('</div>', unsafe_allow_html=True)
    st.divider()


def website_banner(page_name=None):
    image_uri = image_data_uri("pic0")
    if not image_uri:
        return
    banner_copy = {
        "Search hotels": ("Find your next stay in Greece", "Simple stays. Beautiful places."),
        "Book hotel": ("Complete your booking", "Your next Greek stay is just a few details away."),
        "My bookings": ("Your Travel Terra journeys", "View and manage your stays in one place."),
        "Leave a review": ("Share your stay", "Tell us about your Travel Terra experience."),
        "Profile": ("Your Travel Terra profile", "Your account and travel details."),
    }
    title, subtitle = banner_copy.get(page_name or st.session_state.page, banner_copy["Search hotels"])
    html_banner = f'<div class="site-banner"><img src="{image_uri}" alt="Travel Terra Greece"><div class="site-banner-overlay"></div><div class="site-banner-copy"><h1>{safe(title)}</h1><p>{safe(subtitle)}</p></div></div>'
    st.markdown(html_banner,unsafe_allow_html=True)


def profile_page():
    profile = st.session_state.profile or {}
    st.markdown("## Your profile")
    st.caption("Your Travel Terra account details.")
    st.markdown('<div class="profile-card">',unsafe_allow_html=True)
    c1,c2=st.columns(2)
    with c1:
        st.text_input("First name",value=profile.get("first_name", ""),disabled=True)
        st.text_input("Email",value=profile.get("email", ""),disabled=True)
    with c2:
        st.text_input("Last name",value=profile.get("last_name", ""),disabled=True)
        st.text_input("Country",value=profile.get("country", "Greece"),disabled=True)
    st.caption("Profile details are linked to your authenticated Travel Terra account.")
    st.markdown('</div>',unsafe_allow_html=True)


def main():
    if st.session_state.user is None:
        auth_page()
        return
    if not st.session_state.profile:
        load_profile()
    if not st.session_state.profile:
        st.error("Customer profile could not be loaded.")
        if st.button("Sign out"):
            logout()
        return
    valid_pages = ["Search hotels", "Book hotel", "My bookings", "Leave a review", "Profile"]
    if st.session_state.page not in valid_pages:
        st.session_state.page = "Search hotels"
    website_header()
    page = st.session_state.page
    website_banner(page)
    if page == "Search hotels":
        search_page()
    elif page == "Book hotel":
        booking_page()
    elif page == "My bookings":
        bookings_page()
    elif page == "Leave a review":
        reviews_page()
    else:
        profile_page()


main()
