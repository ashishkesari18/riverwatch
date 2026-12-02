"""What riverwatch tracks. Edit WATCHLIST to follow different rivers."""

# NOAA NWPS gauge IDs ("LIDs"). Find more at https://water.noaa.gov
WATCHLIST = [
    "BRKM2",  # Potomac River near Washington DC (Little Falls), MD
    "PORM2",  # Potomac River at Point of Rocks, MD
    "HARP1",  # Susquehanna River at Harrisburg, PA
    "ALBN6",  # Hudson River at Albany, NY
    "HFDC3",  # Connecticut River at Hartford, CT
    "PTTP1",  # Ohio River at Pittsburgh, PA
    "CCNO1",  # Ohio River at Cincinnati, OH
    "EADM7",  # Mississippi River at St. Louis, MO
    "MEMT1",  # Mississippi River at Memphis, TN
    "VCKM6",  # Mississippi River at Vicksburg, MS
    "NORL1",  # Mississippi River at New Orleans, LA
    "KCDM7",  # Missouri River at Kansas City, MO
    "FGON8",  # Red River of the North at Fargo, ND
    "VAPW1",  # Columbia River at Vancouver, WA
    "GUEC1",  # Russian River at Guerneville, CA
]

# The national scan asks for gauges tile by tile, because one request for the
# whole country is too slow. Boxes are (xmin, ymin, xmax, ymax) in lon/lat.
_CONUS = [
    (x, y0, x + 10, y1)
    for x in range(-125, -65, 10)
    for (y0, y1) in ((24, 34), (34, 44), (44, 50))
]
TILES = _CONUS + [
    (-170, 51, -140, 72),  # Alaska (west)
    (-140, 54, -129, 72),  # Alaska (east and panhandle)
    (-161, 18, -154, 23),  # Hawaii
    (-68, 17, -64, 19),    # Puerto Rico and the U.S. Virgin Islands
]

# NWPS flood categories, most severe first.
FLOOD_LEVELS = ["major", "moderate", "minor", "action"]

CATEGORY_STYLE = {
    "major": ("🟣", "Major flood", "#8250df"),
    "moderate": ("🔴", "Moderate flood", "#cf222e"),
    "minor": ("🟠", "Minor flood", "#d4701c"),
    "action": ("🟡", "Action stage", "#bf8700"),
    "no_flooding": ("🟢", "Normal", "#1a7f37"),
}
UNKNOWN_STYLE = ("⚪", "No current data", "#8c959f")

SPARKLINE_DAYS = 30
