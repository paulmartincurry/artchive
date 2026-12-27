# Device test (18 Dec 2026)

Emulated phones, tablets and desktop Safari, against the live site or a local copy. Not a real phone.

WebKit (Safari's engine) once per sandbox:

    PLAYWRIGHT_BROWSERS_PATH=/tmp/pwb node /opt/node-tools/node_modules/playwright/cli.js install webkit
    sudo -E PLAYWRIGHT_BROWSERS_PATH=/tmp/pwb node /opt/node-tools/node_modules/playwright/cli.js install-deps webkit

Run (WebKit needs `PLAYWRIGHT_BROWSERS_PATH=/tmp/pwb`, Chromium `/opt/pw-browsers`; `BASE=http://localhost:8765/artchive/` tests a local copy served from a folder that holds the repo as `artchive/`):

    node journey.js webkit "iPhone SE"     # also "iPhone 15", "iPad Pro 11", desk
    node journey.js chromium "Pixel 7"     # also "Galaxy S9+", desk
    node cold_search.js slow4g "storm at sea"   # Chromium only: first visit and first search on a throttled line

journey.js walks: welcome card, wall scroll, two searches, opening a work, Pair, Studio, Details, Print (each opened, its main download taken, closed with its own ×), Save, the Saved view and Download pile (Deck size), writing and its poster, a `#w/` link, a work page, rights.html. It logs page errors and any page wider than the screen, and writes a screenshot per step. On a one-column phone the wall-scroll step reports "no more tiles" because 56 cards already fill 20,000 px; that is not a fault.
