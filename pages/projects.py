import streamlit as st

from common import ASSETS, figure, first_existing, footer, meta, sheet



def framed(filename, caption=None):
    """Photo in a thin black frame, like the headshot on Home (skipped if missing)."""
    if not (ASSETS / filename).exists():
        return
    with st.container(border=True):
        st.image(str(ASSETS / filename), width="stretch")
        if caption:
            st.markdown(f'<div class="caption">{caption}</div>', unsafe_allow_html=True)


sheet(4, "Projects")
st.write(
    "A running record of what I've built and researched. This page grows as I do. "
    "New projects are added to the list below as I finish them."
)

# --- Featured: Discovery Project -------------------------------------------
st.markdown("## Discovery Project: Wi-Fi E-Ink Desk Calendar")
meta("ECE Discovery Studio · Fall 2026 · Complete · Raspberry Pi Pico WH · MicroPython · Google Apps Script")

intro_photo, intro_text = st.columns([2, 3], gap="large")
with intro_photo:
    framed("discovery.jpg", "The finished display in its printed stand, showing my real Canvas deadlines")
with intro_text:
    st.write(
        "I built a small desk display that shows my day at a glance: the date, my next class or "
        "event, assignments due soon from Canvas, the weather, and my unread email count. It runs "
        "on a Raspberry Pi Pico WH with a 4.2-inch e-ink screen, pulls live data over Wi-Fi, and "
        "keeps its image even with no power, so it looks like a piece of paper sitting on my desk."
    )
    st.markdown("### The Problem")
    st.write(
        "My schedule lives in four places: Google Calendar, Canvas, Gmail, and a weather app. "
        "Checking all of them meant picking up my phone, and picking up my phone usually meant "
        "getting distracted. I wanted one thing on my desk I could glance at without unlocking "
        "anything. My starting pitch was an e-ink calendar mounted on my wall that would show the "
        "date, my events, and the temperature from a sensor, with buttons to flip between pages. "
        "I chose e-ink because it is easy to read, uses almost no power between updates, and does "
        "not glow like another screen."
    )

st.markdown("### The Process")
st.write(
    "**Hardware.** I picked the Raspberry Pi Pico WH because it has built-in Wi-Fi and "
    "pre-soldered headers, and Waveshare's Pico e-Paper board plugs straight onto it with no "
    "wiring. I set up MicroPython in Thonny, ran an LED blink test, then got Waveshare's demo "
    "drawing on the panel."
)
st.write(
    "**First version.** My first program connected to Wi-Fi, asked the Open-Meteo weather API for "
    "the temperature and the date, drew the page into a 1-bit frame buffer, and refreshed the "
    "screen. MicroPython only has a tiny 8x8 pixel font, so I wrote a function that scales each "
    "character up pixel by pixel to make big, readable headlines."
)
figure("fig_eink_diagram.png", "Fig. 2: how data flows from my accounts to the e-ink screen")
st.write(
    "**Backend.** Instead of making the Pico talk to five different services, I wrote a Google "
    "Apps Script web app that gathers my Google Calendar events, Canvas assignments from the "
    "course iCal feed, hourly weather, and my Gmail unread count, and returns one small JSON file. "
    "The Pico makes a single request and just draws. This keeps memory use low (the Pico has "
    "about 200 KB of free RAM) and keeps my login tokens off the device. Since the display lives "
    "on my desk, I switched from battery to USB wall power, which also made a live clock possible."
)
hw_text, hw_photo = st.columns([3, 2], gap="large")
with hw_text:
    st.write(
        "**Enclosure.** I started with a stand from Printables made for Waveshare's standard 4.2-inch "
        "module. It did not fit the Pico version: the side bars were 0.5 mm too long and covered both "
        "buttons. I remixed it in CAD, adding two channels 84 mm apart so the board's standoffs slide "
        "in, plus a relief cut for the ribbon cable. That centered the board and left the buttons free."
    )
with hw_photo:
    framed("hardware.jpg", "Back of the Waveshare Pico-ePaper-4.2 with the Pico WH plugged in, above my remixed stand with its two standoff channels")
figure("fig_stand.png", "Fig. 3: my remix of a Printables stand, with standoff channels added")
st.write(
    "**Pages and polish.** The two buttons on the board now flip between four pages: Home, Due "
    "Soon, Weather, and Email, with dots at the bottom showing which page you are on. The Weather "
    "page has small animated icons and the Home page has a live clock. Both use e-ink partial "
    "refresh, which updates part of the screen in about 0.4 seconds without the full "
    "black-and-white flash."
)
page_shots = [("page_home.jpg", "Home"), ("page_due.jpg", "Due Soon"), ("page_weather.jpg", "Weather"), ("page_email.jpg", "Email")]
present = [(f, c) for f, c in page_shots if (ASSETS / f).exists()]
if present:
    for col, (f, c) in zip(st.columns(len(present)), present):
        with col:
            framed(f, c)
if (ASSETS / "discovery.mp4").exists():
    st.video(str(ASSETS / "discovery.mp4"))

st.markdown("### Successes and Failures")
st.write("Plenty went wrong, and each problem taught me something.")
st.markdown(
    "- **The bigger screen came too late.** I wanted the 7.5-inch panel, but it would not arrive "
    "until December 16. I switched to the 4.2-inch version and redesigned the layout for 400x300 pixels.\n"
    "- **eduroam does not work.** The Pico cannot log in to an enterprise network, so I ran it "
    "on a phone hotspot and planned to register the board on GTother.\n"
    "- **The stand did not fit.** Measuring the board against Waveshare's drawings and remixing "
    "the CAD fixed it.\n"
    "- **Text overflowed.** Long event and assignment names ran off the screen, so I wrote a "
    "fit-to-width layer that shrinks text first and then cuts it at a word.\n"
    "- **Redirect bugs.** MicroPython's requests library crashed on the redirect Google uses for "
    "Apps Script, so I wrote my own HTTPS client with raw sockets and SSL that follows redirects by hand.\n"
    "- **Scope.** I cut the temperature sensor, the alarm buzzer, and battery power to finish on "
    "time, and moved Spotify and Steam pages to a future roadmap."
)
st.write(
    "The biggest success is that it works end to end: real data from my own accounts goes "
    "through my backend, across Wi-Fi, onto a paper-like display that I actually use."
)

st.markdown("### The Outcome")
st.write(
    "The finished calendar sits on my desk in its printed stand and runs from USB power. It shows "
    "four pages of live information, switches pages with the board's buttons, and updates the "
    "clock and weather icons without flashing. The code, CAD files, and photos are going into my "
    "[GitHub](https://github.com/Rlong778)."
)

st.markdown("### ECE Skills Gained")
st.markdown(
    "- **Embedded programming:** MicroPython on a microcontroller with tight RAM limits, driving a "
    "display through a frame buffer, and reading hardware buttons.\n"
    "- **Display hardware:** how e-ink full, fast, and partial refresh trade speed against "
    "ghosting, and when to use each.\n"
    "- **Networking:** Wi-Fi on a microcontroller, HTTPS, raw sockets, and how HTTP redirects really work.\n"
    "- **System design:** splitting work between a cloud backend and a small device, and "
    "designing a compact JSON format between them.\n"
    "- **CAD and fabrication:** reading mechanical drawings, measuring tolerances, and remixing a "
    "3D model to fit real hardware.\n"
    "- **Debugging and scoping:** isolating problems one layer at a time, and cutting features to hit a deadline."
)

st.markdown("### Final Thoughts")
st.write(
    "This project was the first time I took something from an idea to an object I use every day. "
    "It made me more interested in the computer engineering side of ECE, especially embedded "
    "systems and where hardware meets software. I liked that every problem had a real cause I "
    "could track down, whether it was a 0.5 mm part mismatch or a missing redirect header. I plan "
    "to keep going: next I want a Spotify now-playing page, smoother fonts, a right-angle cable, "
    "and a fully original enclosure designed in Fusion."
)

st.divider()

# --- More projects: add a new dict to this list to add a project ------------
PROJECTS = [
    {
        "title": "Box Office Data Dashboard",
        "meta": "Python · Streamlit · pandas · Fall 2026",
        "images": [("boxoffice.png", "Screenshot of the dashboard")],
        "text": (
            "For my Intro to Computing (CS 1301) Web Development lab, I built an interactive web "
            "app that analyzes and visualizes box office data for 1,000 films spanning 30 years. "
            "Using pandas, I cleaned, filtered, and aggregated the revenue data to uncover how box "
            "office trends shifted across three decades. I then designed interactive charts and "
            "tables with user filters, so visitors can explore the records themselves instead of "
            "reading a static report. It was my first time building something people could click "
            "through instead of just running in a terminal, and it taught me how to turn raw data "
            "into a tool someone else can actually use."
        ),
    },
    {
        "title": "Self-Driving Lab for the Discovery of Novel Polymers",
        "meta": "Python · Data Analysis · AM2 Lab, Georgia Tech · 2024",
        "images": [("fig_sdl_loop.png", "Fig. 4: the self-driving lab loop, where my scripts fit")],
        "text": (
            "As a Project ENGAGES Scholar, I spent 15 hours a week in Georgia Tech's AM2 Lab, "
            "contributing to a self-driving lab effort that uses automation to speed up the "
            "discovery of new polymer materials. I wrote Python scripts to process and visualize "
            "tensile strength data from mechanical tests of newly developed polymers, helping turn "
            "raw test results into insights the team could act on. Working alongside graduate "
            "students showed me what real research looks like day to day, and the project "
            "advanced to the regional level of competition."
        ),
    },
]

for p in PROJECTS:
    with st.container(border=True):
        st.markdown(f"## {p['title']}")
        meta(p["meta"])
        st.write(p["text"])
        for img, cap in p["images"]:
            figure(img, cap)

footer()
