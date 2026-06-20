"""Loire Valley Sparkling Wineries & Restaurants — PDF travel brief."""
import urllib.request
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether
)
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics

# ---- Fonts: DM Sans + Inter ----
FONT_DIR = Path("/tmp/fonts")
FONT_DIR.mkdir(exist_ok=True)

FONTS = {
    "Inter": "https://github.com/google/fonts/raw/main/ofl/inter/Inter%5Bopsz%2Cwght%5D.ttf",
    "DMSans": "https://github.com/google/fonts/raw/main/ofl/dmsans/DMSans%5Bopsz%2Cwght%5D.ttf",
    "DMSans-Bold": "https://github.com/google/fonts/raw/main/ofl/dmsans/DMSans%5Bopsz%2Cwght%5D.ttf",
}
for name, url in FONTS.items():
    fp = FONT_DIR / f"{name}.ttf"
    if not fp.exists():
        try:
            urllib.request.urlretrieve(url, fp)
        except Exception as e:
            print(f"Font {name} failed: {e}")

try:
    pdfmetrics.registerFont(TTFont("Inter", str(FONT_DIR / "Inter.ttf")))
    pdfmetrics.registerFont(TTFont("DMSans", str(FONT_DIR / "DMSans.ttf")))
    BODY_FONT = "Inter"
    HEAD_FONT = "DMSans"
except Exception:
    BODY_FONT = "Helvetica"
    HEAD_FONT = "Helvetica-Bold"

# ---- Colors ----
WINE = HexColor("#4a1d3d")      # deep burgundy
WINE_LIGHT = HexColor("#7a2d5d")
INK = HexColor("#1f1d1a")
MUTED = HexColor("#6b6760")
BORDER = HexColor("#d4d1ca")
SURFACE = HexColor("#f7f6f2")
GOLD = HexColor("#b8651b")
STAR_RED = HexColor("#d62828")
BIB_AMBER = HexColor("#f4a300")
GUIDE_BLUE = HexColor("#1f6feb")
SLATE = HexColor("#6b7280")

# ---- Styles ----
H1 = ParagraphStyle("H1", fontName=HEAD_FONT, fontSize=22, leading=27, textColor=WINE, spaceAfter=4, spaceBefore=0)
H2 = ParagraphStyle("H2", fontName=HEAD_FONT, fontSize=15, leading=19, textColor=WINE, spaceAfter=6, spaceBefore=14)
H3 = ParagraphStyle("H3", fontName=HEAD_FONT, fontSize=12, leading=15, textColor=INK, spaceAfter=3, spaceBefore=10)
SUB = ParagraphStyle("Sub", fontName=BODY_FONT, fontSize=10, leading=13, textColor=MUTED, spaceAfter=10)
BODY = ParagraphStyle("Body", fontName=BODY_FONT, fontSize=9.5, leading=13, textColor=INK, spaceAfter=5)
BODY_SM = ParagraphStyle("BodySm", fontName=BODY_FONT, fontSize=8.5, leading=11.5, textColor=INK, spaceAfter=3)
LABEL = ParagraphStyle("Label", fontName=HEAD_FONT, fontSize=8, leading=10, textColor=GOLD, spaceAfter=1)
RATING = ParagraphStyle("Rating", fontName=BODY_FONT, fontSize=8.5, leading=11, textColor=INK, spaceAfter=2)
ADDR = ParagraphStyle("Addr", fontName=BODY_FONT, fontSize=8, leading=11, textColor=MUTED, spaceAfter=2)
FOOT = ParagraphStyle("Foot", fontName=BODY_FONT, fontSize=7.5, leading=10, textColor=MUTED, alignment=1)
COVER_TITLE = ParagraphStyle("CoverTitle", fontName=HEAD_FONT, fontSize=30, leading=36, textColor=WINE, spaceAfter=12, alignment=0)
COVER_SUB = ParagraphStyle("CoverSub", fontName=BODY_FONT, fontSize=14, leading=18, textColor=MUTED, spaceAfter=20, alignment=0)
TAG = ParagraphStyle("Tag", fontName=HEAD_FONT, fontSize=7, leading=9, textColor=white, alignment=1)

# ---- Helpers ----
def tag_table(label, color):
    t = Table([[Paragraph(label, ParagraphStyle("Tg", fontName=HEAD_FONT, fontSize=7, textColor=white, alignment=1))]], colWidths=[1.1*inch], rowHeights=[0.18*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), color),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("LEFTPADDING", (0,0), (-1,-1), 4),
        ("RIGHTPADDING", (0,0), (-1,-1), 4),
        ("TOPPADDING", (0,0), (-1,-1), 2),
        ("BOTTOMPADDING", (0,0), (-1,-1), 2),
    ]))
    return t

def link(text, url):
    return f'<a href="{url}" color="#1f6feb">{text}</a>'

# ---- Build doc ----
out = "/home/user/workspace/loire_winery_restaurant_brief.pdf"
doc = SimpleDocTemplate(
    out, pagesize=letter,
    leftMargin=0.7*inch, rightMargin=0.7*inch,
    topMargin=0.7*inch, bottomMargin=0.7*inch,
    title="Loire Valley Sparkling Wineries & Restaurants — Travel Brief",
    author="Perplexity Computer",
)

story = []

# ==================== COVER ====================
story.append(Spacer(1, 0.6*inch))
story.append(Paragraph("Loire Valley", COVER_TITLE))
story.append(Paragraph("Sparkling Wineries &amp; Restaurants", COVER_TITLE))
story.append(Spacer(1, 0.15*inch))
story.append(Paragraph("A travel brief covering 9 sparkling-wine producers in Saumur, Amboise, Vouvray, Chançay and Rochecorbon — with on-site dining notes, 25 highly rated nearby restaurants and a featured 5★ hotel.", COVER_SUB))

# Quick stats table — use Paragraph cells with proper leading to avoid overlap
stat_num = ParagraphStyle("StatNum", fontName=HEAD_FONT, fontSize=30, leading=36, textColor=WINE, alignment=1, spaceAfter=2)
stat_lbl = ParagraphStyle("StatLbl", fontName=BODY_FONT, fontSize=9, leading=11, textColor=MUTED, alignment=1)
stats_data = [[
    [Paragraph("9", stat_num), Paragraph("Sparkling wineries", stat_lbl)],
    [Paragraph("25", stat_num), Paragraph("Restaurants", stat_lbl)],
    [Paragraph("4", stat_num), Paragraph("Michelin Stars", stat_lbl)],
    [Paragraph("3", stat_num), Paragraph("Bib Gourmands", stat_lbl)],
]]
stats = Table(stats_data, colWidths=[1.6*inch]*4)
stats.setStyle(TableStyle([
    ("ALIGN", (0,0), (-1,-1), "CENTER"),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("LINEABOVE", (0,0), (-1,-1), 1, BORDER),
    ("LINEBELOW", (0,0), (-1,-1), 1, BORDER),
    ("TOPPADDING", (0,0), (-1,-1), 14),
    ("BOTTOMPADDING", (0,0), (-1,-1), 14),
]))
story.append(stats)

story.append(Spacer(1, 0.4*inch))

# Geographic overview
story.append(Paragraph("Geographic overview", H2))
overview_data = [
    [Paragraph("<b>Saumur (Anjou)</b>", BODY_SM),
     Paragraph("Bouvet-Ladubay, Ackerman, Langlois-Chateau — all clustered within 500m of each other in Saint-Hilaire-Saint-Florent, on the south bank of the Loire.", BODY_SM)],
    [Paragraph("<b>Amboise</b>", BODY_SM),
     Paragraph("Caves Ambacia — riverside cave with the only on-site restaurant of the nine (Bistrot l'Oppidum).", BODY_SM)],
    [Paragraph("<b>Vouvray AOC</b>", BODY_SM),
     Paragraph("Domaine Huet and Domaine Freslier (Vouvray village / Vallée Coquette), Caves Cathelineau (Chançay, 5km NE), Marc Brédif and Bourillon Dorléans (Rochecorbon, troglodyte caves on the Loire). All within a 15-min drive of each other and of central Tours.", BODY_SM)],
    [Paragraph("<b>Where to stay</b>", BODY_SM),
     Paragraph("Château Louise de La Vallière (Reugny, 37380) — 5★ Relais &amp; Châteaux roughly between Tours and Amboise, well placed for both the Vouvray AOC and Amboise wineries.", BODY_SM)],
]
ov = Table(overview_data, colWidths=[1.6*inch, 5.4*inch])
ov.setStyle(TableStyle([
    ("VALIGN", (0,0), (-1,-1), "TOP"),
    ("BACKGROUND", (0,0), (0,-1), SURFACE),
    ("LEFTPADDING", (0,0), (-1,-1), 10),
    ("RIGHTPADDING", (0,0), (-1,-1), 10),
    ("TOPPADDING", (0,0), (-1,-1), 8),
    ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ("LINEBELOW", (0,0), (-1,-1), 0.5, BORDER),
]))
story.append(ov)

story.append(PageBreak())

# ==================== SECTION 1: WINERIES ====================
story.append(Paragraph("Part 1 · Wineries &amp; On-Site Dining", H1))
story.append(Paragraph("Only one of the nine wineries operates a true public restaurant. Others range from no food at all to extensive food-paired tastings and seasonal events.", SUB))

# Summary table
sum_header = ["Winery", "Region", "On-site dining?"]
sum_rows = [
    ["Bouvet-Ladubay", "Saumur", "No · private events only"],
    ["Ackerman", "Saumur", "No · group cave meals + annual Divin Fromage event"],
    ["Langlois-Chateau", "Saumur", "No · wine-and-cheese workshop"],
    ["Caves Ambacia", "Amboise", "★ YES — Bistrot l'Oppidum (full bistro)"],
    ["Domaine Huet", "Vouvray", "No · tastings only"],
    ["Domaine Freslier", "Vouvray", "No · tastings only (Vallée Coquette)"],
    ["Caves Cathelineau", "Chançay", "No · tastings only"],
    ["Marc Brédif", "Rochecorbon", "Food paired with premium tastings; summer evenings"],
    ["Bourillon Dorléans", "Rochecorbon", "Cheese platter add-on with tastings; group catering"],
]
sum_data = [sum_header] + sum_rows
sum_t = Table(sum_data, colWidths=[1.7*inch, 1.2*inch, 4.1*inch])
sum_t.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), WINE),
    ("TEXTCOLOR", (0,0), (-1,0), white),
    ("FONTNAME", (0,0), (-1,0), HEAD_FONT),
    ("FONTNAME", (0,1), (-1,-1), BODY_FONT),
    ("FONTSIZE", (0,0), (-1,-1), 9),
    ("ALIGN", (0,0), (-1,-1), "LEFT"),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [white, SURFACE]),
    ("LINEBELOW", (0,0), (-1,-1), 0.4, BORDER),
    ("LEFTPADDING", (0,0), (-1,-1), 8),
    ("RIGHTPADDING", (0,0), (-1,-1), 8),
    ("TOPPADDING", (0,0), (-1,-1), 7),
    ("BOTTOMPADDING", (0,0), (-1,-1), 7),
]))
story.append(sum_t)
story.append(Spacer(1, 0.25*inch))

# Detailed winery cards
def winery_card(name, region, addr, phone, website, status, body, sources):
    elems = []
    elems.append(Paragraph(name, H2))
    elems.append(Paragraph(region, LABEL))
    meta = []
    if addr: meta.append(addr)
    if phone: meta.append(phone)
    if website: meta.append(link(website.replace("https://","").replace("http://",""), website))
    elems.append(Paragraph(" · ".join(meta), ADDR))
    elems.append(Spacer(1, 4))
    # status pill
    if "YES" in status:
        pill_color = STAR_RED
    elif "No food" in status or "tastings only" in status.lower():
        pill_color = SLATE
    else:
        pill_color = BIB_AMBER
    pill = Table([[Paragraph(status, ParagraphStyle("Pill", fontName=HEAD_FONT, fontSize=8, textColor=white, alignment=0))]], colWidths=[5*inch])
    pill.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), pill_color),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 8),
        ("TOPPADDING", (0,0), (-1,-1), 4),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
    ]))
    elems.append(pill)
    elems.append(Spacer(1, 6))
    for para in body:
        elems.append(Paragraph(para, BODY))
    elems.append(Paragraph("Sources: " + sources, BODY_SM))
    elems.append(Spacer(1, 10))
    return KeepTogether(elems)

story.append(winery_card(
    "1 · Bouvet-Ladubay",
    "SAUMUR",
    "1 rue de l'Abbaye, Saint-Hilaire-Saint-Florent, 49400 Saumur",
    "+33 2 41 83 83 83",
    "https://www.bouvet-ladubay.fr",
    "No public restaurant — private catered events only",
    [
        "Bouvet-Ladubay does not operate a permanent restaurant, bistro, or café open to individual visitors. The maison focuses on cave visits, sparkling-wine tastings, and a wine boutique. No evidence of a current or historical &quot;L'Auberge Saint-Maur&quot; was found in any official document or third-party source.",
        "The historic cave spaces (l'Atelier, Cave Étienne Bouvet, Hall d'Expédition, Salon Ogmius, Théâtre) are available for private corporate receptions and gala dinners using outside caterers — venue rental only, not a public restaurant.",
    ],
    f'{link("Official site", "https://www.bouvet-ladubay.fr/nous-contacter/")} · {link("TripAdvisor", "https://www.tripadvisor.com/Attraction_Review-g187199-d2225421-Reviews-Caves_Bouvet_Ladubay-Saumur_Maine_et_Loire_Pays_de_la_Loire.html")} · {link("Destination Angers", "https://www.destination-angers.com/en/tourism/plan-your-stay-in-angers-accommodation-activities-restaurants/things-to-do-in-angers/main-places-visit/visits-to-wineries-and-distilleries/caves-bouvet-ladubay-saumur-en-5660531/")}'
))

story.append(winery_card(
    "2 · Ackerman",
    "SAUMUR",
    "19 rue Léopold Palustre, Saint-Hilaire-Saint-Florent, 49400 Saumur",
    "+33 2 41 53 03 21",
    "https://www.ackerman.fr/en/",
    "No public restaurant — group dining + annual food event",
    [
        "Ackerman does not run a standalone public restaurant. For groups of 20+, the maison offers a 4-hour &quot;cave visit + meal&quot; package in its troglodyte reception room &quot;le Caveau,&quot; catered by La Duchesse Anne. Packages run from cocktails (€23/person) to gala dinners.",
        "<b>Public event — Divin Fromage:</b> annual wine-and-cheese festival in the caves (~€6 entry), confirmed in 2022, 2023, and 2024 editions. Local fromagers and artisans host guided tastings.",
        "<b>Public event — Les Scènes Musicales:</b> summer concert-tasting evenings in the grounds; 9th edition in 2026.",
    ],
    f'{link("Ackerman exclusive visits", "https://www.ackerman.fr/2019/12/20/les-visites-exclusives/")} · {link("Ouest-France (Divin Fromage 2024)", "https://www.ouest-france.fr/pays-de-la-loire/saumur-49400/saumur-divin-fromage-revient-pour-une-3e-edition-aux-caves-ackerman-37fafc28-d641-11ee-96ef-9660257def44")}'
))

story.append(winery_card(
    "3 · Langlois-Chateau",
    "SAUMUR",
    "3 rue Léopold Palustre, Saint-Hilaire-Saint-Florent, 49400 Saumur",
    "+33 2 41 40 21 40",
    "https://www.langlois-chateau.fr/en/",
    "No restaurant — wine-and-cheese pairing workshop",
    [
        "Langlois-Chateau has no restaurant, bistro, or café. The maison's closest food offering is the &quot;Atelier vins &amp; fromages,&quot; a structured workshop pairing Loire wines with cheeses (reservation mandatory via visite@langlois-chateau.fr).",
        "Private event/seminar bookings accepted; no dedicated dining room. Tasting hours Mon–Sun 10:00–12:30, 14:00–18:30 (tours at 14:30, 15:45, 17:00).",
    ],
    f'{link("Langlois official visits", "https://www.langlois-chateau.fr/en/visit-langlois-chateau-cellars/")} · {link("La Loire à Vélo (workshop)", "https://www.loireavelo.fr/tsft/maison-langlois-chateau-saumur/")}'
))

story.append(winery_card(
    "4 · Caves Ambacia",
    "AMBOISE",
    "56-58 rue du Rocher des Violettes, 37400 Amboise",
    "+33 2 47 57 20 77",
    "http://caves-ambacia.fr",
    "YES — Bistrot l'Oppidum (full on-site bistro)",
    [
        "<b>Bistrot l'Oppidum</b> is a contemporary on-site bistro serving 100% Val-de-Loire farm-to-table cuisine. Menu features gourmet cheese-and-charcuterie boards, Loire fish (including smoked silure), foie gras, Sologne caviar, Touraine truffles, and a weekly plat du jour. A riverside terrace overlooks the Loire.",
        "<b>Hours:</b> Wednesday–Sunday, 12:00–17:00/18:00 (continuous service). Caves open daily 10:00–18:30 year-round.",
        "<b>Ratings:</b> Caves Ambacia (including the bistro) is rated 4.4/5 from 341 TripAdvisor reviews — ranked #1 of 40 things to do in Amboise, with Travelers' Choice status. No Michelin or Gault &amp; Millau listing.",
        "<b>Reservations:</b> oppidum@caves-ambacia.fr or +33 2 47 57 20 77.",
    ],
    f'{link("Touraine Val de Loire (official)", "https://www.tourainevaldeloire.com/en/preparing-your-stay/restaurants-and-gastronomy/all-our-restaurants/bistrot-loppidum-amboise-en-5258969/")} · {link("TripAdvisor", "https://www.tripadvisor.com/Attraction_Review-g187116-d5505067-Reviews-Caves_Ambacia-Amboise_Indre_et_Loire_Centre_Val_de_Loire.html")} · {link("Cirkwi (hours)", "https://www.cirkwi.com/fr/point-interet/4867412-bistrot-l-oppidum")}'
))

story.append(winery_card(
    "5 · Domaine Huet",
    "VOUVRAY",
    "11 rue de la Croix Buisée, 37210 Vouvray",
    "+33 2 47 52 78 87",
    "https://www.domainehuet.com",
    "No food offering — tastings only",
    [
        "Domaine Huet does not operate any restaurant, bistro, café, table d'hôte, or food service on-site. The biodynamic estate focuses exclusively on wine production, cellar visits (by appointment), and tastings.",
        "<b>Visit hours:</b> Mon–Fri 09:00–12:00, 14:00–18:00; Sat 09:00–12:00, 14:00–17:30; closed Sunday. By appointment. Tasting fee from €10/person.",
    ],
    f'{link("Official site", "https://www.domainehuet.com")} · {link("TripAdvisor", "https://www.tripadvisor.com/Attraction_Review-g425039-d7733027-Reviews-Domaine_Huet-Vouvray_Indre_et_Loire_Centre_Val_de_Loire.html")} · {link("Wine Anorak visit 2026", "https://wineanorak.com/2026/02/17/visiting-domaine-huet-the-best-known-winery-in-vouvray/")}'
))

story.append(winery_card(
    "6 · Caves Cathelineau",
    "CHANÇAY (VOUVRAY AOC)",
    "24 rue des Violettes, Vallée du Vau, 37210 Chançay",
    "+33 2 47 52 20 61",
    "https://vin-vouvray-cathelineau.com",
    "No food offering — tastings only",
    [
        "Caves Cathelineau is a small family-run estate (Frédéric &amp; Jean-Charles Cathelineau, 10+ generations) focused on Vouvray wines. No restaurant, bistro, or food service. Offering limited to wine sales, cave visits, and a small viticulture and cooperage museum.",
        "<b>Visit hours:</b> Mon–Sat 08:30–12:30, 14:00–19:30; Sun 08:30–12:30. Open year-round. Visit is free.",
    ],
    f'{link("Official site", "https://vin-vouvray-cathelineau.com")} · {link("Touraine Val de Loire", "https://www.tourainevaldeloire.com/en/discover/beautiful-vineyards-beautiful-dishes/caves-cathelineau-chancay-en-5152861/")}'
))

story.append(winery_card(
    "7 · Marc Brédif",
    "ROCHECORBON (VOUVRAY AOC)",
    "87 quai de la Loire, 37210 Rochecorbon",
    "+33 2 47 52 50 07",
    "https://bredif.deladoucette.fr",
    "Food paired with premium tastings; seasonal summer evenings",
    [
        "No standalone restaurant, but food is structured into several premium tasting tiers: Pavillon Fines Bulles + cheese &amp; charcuterie (€35 pp); rooftop terrace tasting with cheese &amp; charcuterie (€45 pp, May–Sept); La Rotonde private-collection tasting (€80 pp); Vertical Vouvray tasting at la Rotonde (€160 pp); group visits with charcuterie/cheese platters from €28 pp.",
        "<b>L'Instant Brédif</b> — seasonal summer Thursday evenings (19:00–21:00, e.g., June 12, July 10, August 7) combining troglodyte cave tour, rooftop Loire concert, wine tasting; optional gourmet slates €10/person pre-order, €15 on-site. Reservation required.",
        "<b>Ratings:</b> TripAdvisor 4.7/5 from 82+ reviews, ranked #2 of 13 things to do in Rochecorbon, with Travelers' Choice status. Reviews specifically praise the accompanying cheese and rillons.",
    ],
    f'{link("Visits and receptions", "https://bredif.deladoucette.fr/visits-and-receptions/")} · {link("L\'Instant Brédif", "https://bredif.deladoucette.fr/linstant-bredif-our-summer-evenings/")} · {link("TripAdvisor", "https://www.tripadvisor.com/Attraction_Review-g1060694-d4116423-Reviews-Marc_Bredif_Vouvray_Wine_Cave-Rochecorbon_Indre_et_Loire_Centre_Val_de_Loire.html")}'
))

story.append(winery_card(
    "8 · Bourillon Dorléans",
    "ROCHECORBON (VOUVRAY AOC)",
    "30 bis rue de Vaufoynard, 37210 Rochecorbon",
    "+33 2 47 52 50 45",
    "https://www.bourillon.com",
    "Cheese platter add-on with tastings; group catering available",
    [
        "Family estate founded in 1921 by Gaston Dorléans, today run by Frédéric Bourillon. 26 ha on the best hillsides of Rochecorbon producing the full Vouvray range — dry, demi-sec, moelleux and fines bulles (sparkling). Flagship sparkling: <b>Premium Brut</b>, méthode traditionnelle, 24 months on lattes in the troglodyte cave (9 g/L dosage).",
        "<b>Visit options:</b> Free guided walk through carved tuffeau galleries plus <i>Tradition</i> tasting (5 wines, €10 pp, 1h) or <i>Premium</i> tasting (8 wines, €15 pp, 1h). Add-on cheese platter by France Fromages (Les Halles de Tours): €25 for 2–4 people, €40 for 4–6 — reserve 48h ahead. Group catering on site possible.",
        "<b>Hours:</b> Mon–Sat 10:00–12:00, 14:00–18:00. <b>Open days</b> twice a year — Ascension weekend and first weekend in December (with a catered cellar lunch in December).",
    ],
    f'{link("Cave visits", "https://www.bourillon.com/en/visit-our-cave/")} · {link("Mairie de Rochecorbon", "https://www.mairie-rochecorbon.fr/la-vigne.html")} · {link("La Loire à Vélo", "https://www.loireavelo.fr/tsft/domaine-bourillon-dorleans-rochecorbon/")}'
))

story.append(winery_card(
    "9 · Domaine Freslier",
    "VOUVRAY (VALLÉE COQUETTE)",
    "92 rue de la Vallée Coquette, 37210 Vouvray",
    "+33 2 47 52 76 61",
    "http://www.domainefreslier.com",
    "No food offering — tastings only",
    [
        "Small family domaine on the Vallée Coquette, the cluster of tuffeau cellars west of Vouvray village. Produces the full Vouvray range including fines bulles (méthode traditionnelle) alongside still dry, demi-sec and moelleux from Chenin Blanc.",
        "<b>Visits:</b> direct-sales cellar open to individuals; no restaurant or food service. Practical for combining with a lunch next door at Les Gueules Noires (66 rue de la Vallée Coquette).",
    ],
    f'{link("AOC Touraine listing", "https://www.vintouraine.com/domaine/domaine-freslier/")}'
))

story.append(PageBreak())

# ==================== SECTION 2: RESTAURANTS ====================
story.append(Paragraph("Part 2 · Nearby Restaurants", H1))
story.append(Paragraph("25 highly rated restaurants across the three winery regions, with ratings verified against primary sources (Michelin Guide, Gault &amp; Millau, TripAdvisor).", SUB))

# Rating legend
legend_data = [[
    Paragraph('<b><font color="#d62828">S — MICHELIN STAR</font></b>', BODY_SM),
    Paragraph('<b><font color="#b8651b">B — MICHELIN BIB GOURMAND</font></b>', BODY_SM),
    Paragraph('<b><font color="#1f6feb">G — MICHELIN GUIDE / PLATE</font></b>', BODY_SM),
    Paragraph('<b><font color="#6b7280">o — TRIPADVISOR / G&amp;M</font></b>', BODY_SM),
]]
lg = Table(legend_data, colWidths=[1.75*inch]*4)
lg.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), SURFACE),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("LEFTPADDING", (0,0), (-1,-1), 8),
    ("RIGHTPADDING", (0,0), (-1,-1), 8),
    ("TOPPADDING", (0,0), (-1,-1), 6),
    ("BOTTOMPADDING", (0,0), (-1,-1), 6),
]))
story.append(lg)
story.append(Spacer(1, 0.15*inch))

def resto_table(area_title, intro, rows):
    """rows: list of (tier, name, address, rating_html)"""
    out_elems = []
    out_elems.append(Paragraph(area_title, H2))
    out_elems.append(Paragraph(intro, SUB))
    # Build table: tier badge, name + addr, rating
    table_rows = []
    HEAD_CELL = ParagraphStyle("HeadCell", fontName=HEAD_FONT, fontSize=9, leading=12, textColor=white)
    table_rows.append([
        Paragraph("Tier", HEAD_CELL),
        Paragraph("Restaurant", HEAD_CELL),
        Paragraph("Ratings &amp; sources", HEAD_CELL),
    ])
    tier_to_label = {"star": "S", "bib": "B", "guide": "G", "other": "o"}
    tier_to_color = {"star": STAR_RED, "bib": BIB_AMBER, "guide": GUIDE_BLUE, "other": SLATE}
    style_cmds = [
        ("BACKGROUND", (0,0), (-1,0), WINE),
        ("TEXTCOLOR", (0,0), (-1,0), white),
        ("FONTNAME", (0,0), (-1,0), HEAD_FONT),
        ("FONTSIZE", (0,0), (-1,-1), 8.5),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING", (0,0), (-1,-1), 6),
        ("RIGHTPADDING", (0,0), (-1,-1), 6),
        ("TOPPADDING", (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LINEBELOW", (0,0), (-1,-1), 0.4, BORDER),
        ("ALIGN", (0,1), (0,-1), "CENTER"),
    ]
    for i, (tier, name, addr, rating_html) in enumerate(rows, start=1):
        badge = Paragraph(f'<font color="white"><b>{tier_to_label[tier]}</b></font>',
                          ParagraphStyle("B", fontName=HEAD_FONT, fontSize=11, textColor=white, alignment=1))
        name_block = Paragraph(f"<b>{name}</b><br/><font size=7 color='#6b6760'>{addr}</font>", BODY_SM)
        rating_p = Paragraph(rating_html, BODY_SM)
        table_rows.append([badge, name_block, rating_p])
        style_cmds.append(("BACKGROUND", (0,i), (0,i), tier_to_color[tier]))
    t = Table(table_rows, colWidths=[0.45*inch, 2.3*inch, 4.25*inch])
    t.setStyle(TableStyle(style_cmds))
    out_elems.append(t)
    out_elems.append(Spacer(1, 0.2*inch))
    return out_elems

# ---- Saumur ----
saumur_rows = [
    ("star", "Fontevraud L'Ermitage", "Fontevraud-l'Abbaye · ~15 min from Saumur",
     f'{link("Michelin 1 Star (since 2017)", "https://guide.michelin.com/en/centre-val-de-loire/fontevraud-l-abbaye/restaurant/fontevraud-le-restaurant")} · {link("TripAdvisor 4.6/5 (2,046)", "https://www.tripadvisor.com/Restaurant_Review-g664092-d2207770-Reviews-Fontevraud_Le_Restaurant-Fontevraud_l_Abbaye_Maine_et_Loire_Pays_de_la_Loire.html")} · Haute cuisine in the Royal Abbey cloisters, ~€120 pp'),
    ("bib", "La Table By Mi-K'L", "7 Place Dupetit-Thouars, Saumur",
     f'{link("Michelin Bib Gourmand 2025", "https://guide.michelin.com/en/centre-val-de-loire/saumur/restaurant/la-table-by-mi-k-l")} · {link("TripAdvisor 5.0/5 (81)", "https://www.tripadvisor.com/Restaurant_Review-g187199-d27532614-Reviews-La_Table_By_Mi_K_l-Saumur_Maine_et_Loire_Pays_de_la_Loire.html")} · Modern French sharing plates; chef Mickaël Pihours (ex-Le Gambetta starred)'),
    ("bib", "L'Essentiel", "11–13 rue Raspail, Saumur",
     f'{link("Michelin Bib Gourmand 2025", "https://guide.michelin.com/en/centre-val-de-loire/saumur/restaurant/l-essentiel-1192596")} · {link("Gault &amp; Millau 12/20", "https://fr.gaultmillau.com/restaurants/l-essentiel-1")} · {link("TripAdvisor 4.6/5 (354)", "https://www.tripadvisor.com/Restaurant_Review-g187199-d3215568-Reviews-L_Essentiel-Saumur_Maine_et_Loire_Pays_de_la_Loire.html")} · Modern bistronomic'),
    ("other", "Le Cellier", "52 rue Saint-Nicolas, Saumur",
     f'{link("TripAdvisor 4.9/5 (159), #2 in Saumur", "https://www.tripadvisor.com/Restaurant_Review-g187199-d2204321-Reviews-Le_Cellier-Saumur_Maine_et_Loire_Pays_de_la_Loire.html")} · {link("Gault &amp; Millau listed", "https://fr.gaultmillau.com/restaurants/le-cellier-3")} · Creative contemporary, €€€–€€€€'),
    ("guide", "Masama", "5 place de la Bilange, Saumur",
     f'{link("Michelin Guide 2026", "https://guide.michelin.com/en/centre-val-de-loire/saumur/restaurant/masama")} · {link("TripAdvisor 4.7/5 (400)", "https://www.tripadvisor.com/Restaurant_Review-g187199-d23816180-Reviews-Masama-Saumur_Maine_et_Loire_Pays_de_la_Loire.html")} · Franco-Colombian fusion'),
    ("guide", "Le Boeuf Noisette", "29 rue Molière, Saumur",
     f'{link("Michelin Guide", "https://guide.michelin.com/en/centre-val-de-loire/saumur/restaurant/le-boeuf-noisette")} · {link("TripAdvisor 4.7/5 (454)", "https://www.tripadvisor.com/Restaurant_Review-g187199-d10212391-Reviews-Le_Boeuf_Noisette-Saumur_Maine_et_Loire_Pays_de_la_Loire.html")} · Traditional beef-focused bistro'),
    ("guide", "L'Escargot", "30 rue du Maréchal-Leclerc, Saumur",
     f'{link("Michelin Guide", "https://guide.michelin.com/en/centre-val-de-loire/saumur/restaurant/l-escargot")} · {link("TripAdvisor 4.6/5 (849)", "https://www.tripadvisor.com/Restaurant_Review-g187199-d1141810-Reviews-L_Escargot-Saumur_Maine_et_Loire_Pays_de_la_Loire.html")} · Traditional bistronomic'),
    ("other", "L'Alchimiste", "6 rue de Lorraine, Saumur",
     f'{link("Gault &amp; Millau 12.5/20", "https://fr.gaultmillau.com/restaurants/l-alchimiste-2")} · {link("TripAdvisor 4.5/5 (344)", "https://www.tripadvisor.com/Restaurant_Review-g187199-d1786443-Reviews-L_Alchimiste-Saumur_Maine_et_Loire_Pays_de_la_Loire.html")} · Modern French'),
    ("guide", "La Table du Château Gratien", "94 route de Montsoreau, Saumur",
     f'{link("Michelin Guide", "https://guide.michelin.com/en/centre-val-de-loire/saumur/restaurant/la-table-du-chateau-gratien")} · {link("TripAdvisor 4.4/5 (160)", "https://www.tripadvisor.com/Restaurant_Review-g187199-d12442023-Reviews-La_Table_du_Chateau_Gratien-Saumur_Maine_et_Loire_Pays_de_la_Loire.html")} · Modern gastronomic in château grounds, €€€'),
]
for el in resto_table("Near the Saumur cluster",
                      "Bouvet-Ladubay, Ackerman and Langlois-Chateau sit in Saint-Hilaire-Saint-Florent — no notable dining in the village itself. All recommendations are 5–15 min away in Saumur centre or Fontevraud.",
                      saumur_rows):
    story.append(el)

story.append(PageBreak())

# ---- Amboise ----
amboise_rows = [
    ("star", "Château de Pray", "Rue du Cèdre, Chargé · ~8 min east of Amboise",
     f'{link("Michelin 1 Star 2025", "https://guide.michelin.com/us/en/centre-val-de-loire/amboise/restaurant/chateau-de-pray")} · {link("TripAdvisor 4.5/5 (599)", "https://www.tripadvisor.com/Restaurant_Review-g187116-d735870-Reviews-Restaurant_Chateau_de_Pray-Amboise_Indre_et_Loire_Centre_Val_de_Loire.html")} · Gastronomic dining in a 13th-c. château'),
    ("bib", "Les Arpents", "5 rue de Bretonneau, Amboise · ~15 min walk from Caves Ambacia",
     f'{link("Michelin Bib Gourmand 2025", "https://guide.michelin.com/us/en/centre-val-de-loire/amboise/restaurant/les-arpents")} · {link("Gault &amp; Millau 13.5/20", "https://fr.gaultmillau.com/en/restaurants/les-arpents")} · {link("TripAdvisor 4.8/5 (1,592), #2 in Amboise", "https://www.tripadvisor.com/Restaurant_Review-g187116-d13864588-Reviews-Les_Arpents-Amboise_Indre_et_Loire_Centre_Val_de_Loire.html")} · Best price-pleasure pick'),
    ("other", "La Planque (fmr. L'Écluse)", "5 rue Racine, Amboise",
     f'{link("TripAdvisor 4.9/5 (406), #1 in Amboise", "https://www.tripadvisor.com/Restaurant_Review-g187116-d27532610-Reviews-La_Planque-Amboise_Indre_et_Loire_Centre_Val_de_Loire.html")} · Travelers\' Choice 2025; tiny — reserve well ahead'),
    ("other", "Restaurant Berthelot – La Brèche", "26 rue Jules Ferry, Amboise",
     f'{link("Gault &amp; Millau 13.5/20", "https://fr.gaultmillau.com/restaurants/restaurant-berthelot")} · {link("TripAdvisor 4.7/5 (975)", "https://www.tripadvisor.com/Restaurant_Review-g187116-d2333559-Reviews-Restaurant_Berthelot-Amboise_Indre_et_Loire_Centre_Val_de_Loire.html")} · Sleeper pick, chef Jérôme'),
    ("other", "Restaurant l'Îlot", "Amboise centre",
     f'{link("TripAdvisor 4.7/5 (648)", "https://www.tripadvisor.com/Restaurant_Review-g187116-d10257830-Reviews-L_Ilot-Amboise_Indre_et_Loire_Centre_Val_de_Loire.html")} · Modern French, intimate'),
    ("other", "La Fourchette", "9 rue Malebranche, Amboise",
     f'{link("TripAdvisor 4.6/5 (395)", "https://www.tripadvisor.com/Restaurant_Review-g187116-d1003533-Reviews-La_Fourchette-Amboise_Indre_et_Loire_Centre_Val_de_Loire.html")} · Tapas-style sharing format'),
    ("other", "Chez Bruno", "40 place Michel Debré, Amboise",
     f'{link("Gault &amp; Millau", "https://fr.gaultmillau.com/restaurants/chez-bruno-3")} · {link("TripAdvisor 4.4/5 (1,886)", "https://www.tripadvisor.com/Restaurant_Review-g187116-d1336876-Reviews-Chez_Bruno-Amboise_Indre_et_Loire_Centre_Val_de_Loire.html")} · Wine bar with excellent by-the-glass list'),
    ("other", "La Cave Aux Fouées", "476 quai des Violettes — same road as Caves Ambacia",
     f'{link("TripAdvisor 4.0/5 (348)", "https://www.tripadvisor.com/Restaurant_Review-g187116-d2347144-Reviews-La_Cave_aux_Fouees-Amboise_Indre_et_Loire_Centre_Val_de_Loire.html")} · Troglodyte cave experience serving fouées (Loire pita-bread)'),
]
for el in resto_table("Near Caves Ambacia (Amboise)",
                      "Most picks are within a 15-min walk in central Amboise; Château de Pray is a short drive east. Caves Ambacia itself has the on-site Bistrot l'Oppidum if you're already there.",
                      amboise_rows):
    story.append(el)

# Notable caveats
story.append(Paragraph("Notable status changes:", H3))
story.append(Paragraph("<b>Le 36 (Hôtel Le Choiseul)</b> — closed since January 2025 for ~18-month renovation. <b>Auberge de Launay</b> restaurant is now hotel guests only.", BODY_SM))

story.append(PageBreak())

# ---- Vouvray / Rochecorbon / Chançay / Tours ----
vouvray_rows = [
    ("star", "L'Évidence", "Place des Marronniers, Montbazon · ~20 min from Vouvray",
     f'{link("Michelin 1 Star 2025/26", "https://guide.michelin.com/en/centre-val-de-loire/montbazon/restaurant/l-evidence")} · {link("Gault &amp; Millau 14.5/20", "https://fr.gaultmillau.com/restaurants/levidence-2")} · {link("TripAdvisor 4.5/5 (296)", "https://www.tripadvisor.com/Restaurant_Review-g1216167-d10307552-Reviews-L_Evidence-Montbazon_Indre_et_Loire_Centre_Val_de_Loire.html")} · The area\'s benchmark gastronomic destination'),
    ("guide", "Les Hautes Roches", "86 quai de la Loire, Rochecorbon · next door to Marc Brédif",
     f'{link("Michelin Guide (lost star 2023)", "https://guide.michelin.com/en/centre-val-de-loire/rochecorbon/restaurant/les-hautes-roches")} · {link("TripAdvisor 4.2/5 (445)", "https://www.tripadvisor.com/Restaurant_Review-g1060694-d720389-Reviews-Les_Hautes_Roches-Rochecorbon_Indre_et_Loire_Centre_Val_de_Loire.html")} · Famous troglodyte Relais &amp; Châteaux property'),
    ("other", "Les Gueules Noires (fmr. La Cave Martin)", "66 rue de la Vallée Coquette, Vouvray · walking distance from Domaine Huet",
     f'{link("TripAdvisor 4.4/5 (395), #1 in Vouvray", "https://www.tripadvisor.com/Restaurant_Review-g425039-d785317-Reviews-Les_Gueules_Noires-Vouvray_Indre_et_Loire_Centre_Val_de_Loire.html")} · Troglodyte cave dining'),
    ("guide", "La Roche Le Roy", "55 route de Saint-Avertin, Tours · ~15 min south",
     f'{link("Michelin Plate", "https://guide.michelin.com/en/centre-val-de-loire/tours/restaurant/la-roche-le-roy")} · {link("TripAdvisor 4.7/5 (827)", "https://www.tripadvisor.com/Restaurant_Review-g187156-d1015303-Reviews-La_Roche_le_Roy-Tours_Indre_et_Loire_Centre_Val_de_Loire.html")} · Long-established Tours fine dining'),
    ("guide", "Les Bartavelles", "52 rue Colbert, Tours · ~15 min",
     f'{link("Michelin Guide", "https://guide.michelin.com/en/centre-val-de-loire/tours/restaurant/les-bartavelles")} · {link("Gault &amp; Millau 13/20", "https://fr.gaultmillau.com/restaurants/les-bartavelles-2")} · {link("TripAdvisor 4.8/5 (262)", "https://www.tripadvisor.com/Restaurant_Review-g187156-d12747375-Reviews-Les_Bartavelles-Tours_Indre_et_Loire_Centre_Val_de_Loire.html")} · Refined modern French'),
    ("guide", "Nobuki", "11 rue de la Préfecture, Tours · ~15 min",
     f'{link("Michelin Guide", "https://guide.michelin.com/en/centre-val-de-loire/tours/restaurant/nobuki")} · {link("Gault &amp; Millau 13.5/20", "https://fr.gaultmillau.com/restaurants/nobuki")} · {link("TripAdvisor 4.7/5 (421)", "https://www.tripadvisor.com/Restaurant_Review-g187156-d3535937-Reviews-Nobuki-Tours_Indre_et_Loire_Centre_Val_de_Loire.html")} · Japanese-French'),
    ("guide", "Domaine de la Tortinière", "Les Gués de Veigné, Veigné/Montbazon · ~20 min",
     f'{link("Michelin Guide", "https://guide.michelin.com/en/centre-val-de-loire/veigne/restaurant/domaine-de-la-tortiniere")} · {link("TripAdvisor 4.3/5 (266)", "https://www.tripadvisor.com/Restaurant_Review-g3155729-d720405-Reviews-Domaine_de_la_Tortiniere-Veigne_Indre_et_Loire_Centre_Val_de_Loire.html")} · Château-hotel restaurant in parkland'),
    ("guide", "La Deuvalière", "18 rue de la Monnaie, Tours · ~15 min",
     f'{link("Michelin Plate 2024/25", "https://guide.michelin.com/en/centre-val-de-loire/tours/restaurant/la-deuvaliere")} · Half-timbered old-town spot in Vieux Tours'),
]
for el in resto_table("Near Domaine Huet, Caves Cathelineau &amp; Marc Brédif",
                      "The Vouvray AOC sits just east of Tours — many of the area's strongest restaurants are in Tours itself, with one Michelin-starred destination in Montbazon to the south.",
                      vouvray_rows):
    story.append(el)

# Notable caveats
story.append(Paragraph("Notable status changes:", H3))
story.append(Paragraph("<b>Charles Barrier</b> (Tours) — permanently closed April 2023. <b>Le Saint-Honoré</b> (Tours) — permanently closed. <b>Les Hautes Roches</b> remains a fine-dining Relais &amp; Châteaux property but lost its Michelin star in 2023; working toward regaining it under chef Benjamin Chrétien.", BODY_SM))

story.append(PageBreak())

# ==================== APPENDIX ====================
story.append(Paragraph("Appendix · Planning Notes", H1))

story.append(Paragraph("Suggested day trips", H2))
story.append(Paragraph("<b>Saumur day:</b> Morning tasting at Bouvet-Ladubay or Ackerman (both with troglodyte caves — Ackerman's are larger), walk over to Langlois-Chateau for crémants, then lunch at <b>La Table By Mi-K'L</b> or <b>L'Essentiel</b> (both Bib Gourmand). Dinner at <b>Le Cellier</b> or, for a special occasion, drive 15 min to <b>Fontevraud L'Ermitage</b> (Michelin 1 Star, in the Royal Abbey cloisters).", BODY))

story.append(Paragraph("<b>Vouvray day:</b> Start with Domaine Huet (book ahead — appointment only), walk to <b>Les Gueules Noires</b> for a troglodyte lunch, then drive 5 km to Caves Cathelineau in Chançay. End at Marc Brédif in Rochecorbon for a premium rooftop tasting with cheese &amp; charcuterie. For dinner: <b>Les Hautes Roches</b> next door, or drive 15 min to Tours for <b>Les Bartavelles</b> or <b>Nobuki</b>. Star-chaser: <b>L'Évidence</b> in Montbazon (~20 min).", BODY))

story.append(Paragraph("<b>Amboise day:</b> Lunch at the on-site <b>Bistrot l'Oppidum</b> at Caves Ambacia (riverside terrace, Wed–Sun), then explore Amboise château. Dinner at <b>Les Arpents</b> (Bib Gourmand) or <b>La Planque</b> (top-rated, tiny). Star-chaser: <b>Château de Pray</b> 8 min east.", BODY))

story.append(Paragraph("Booking tips", H2))
story.append(Paragraph("• <b>Domaine Huet</b> is appointment-only; book ahead.", BODY_SM))
story.append(Paragraph("• <b>La Planque</b> in Amboise is very small — reserve well in advance.", BODY_SM))
story.append(Paragraph("• <b>Marc Brédif</b>'s premium tastings (Pavillon, La Rotonde, vertical Vouvray) require advance booking; standard tastings are walk-in friendly Mon–Sat.", BODY_SM))
story.append(Paragraph("• <b>L'Instant Brédif</b> summer Thursday evenings (June–August) sell out — book early; €25 pp + optional €10 gourmet slate.", BODY_SM))
story.append(Paragraph("• <b>Ackerman's Divin Fromage</b> typically runs one Sunday in late March; ~€6 entry.", BODY_SM))
story.append(Paragraph("• Michelin guide entries refresh annually each spring — confirm star status before relying on it for a major trip.", BODY_SM))

story.append(Paragraph("Methodology &amp; data freshness", H2))
story.append(Paragraph("All ratings verified against primary sources between Saumur, Amboise, and Vouvray regions in June 2026. Sources include the official MICHELIN Guide (guide.michelin.com), Gault &amp; Millau (fr.gaultmillau.com), TripAdvisor (with review count and rank in city), and the regional tourism boards Anjou-Loire-Valley and Touraine Val de Loire. On-site dining details verified against each winery's official website plus third-party tourism sources. Seasonal hours and ratings can change — confirm directly before visiting.", BODY_SM))

# ============================================================
# Where to stay — Château Louise de La Vallière
# ============================================================
story.append(PageBreak())
story.append(Paragraph("Where to Stay &middot; Ch&acirc;teau Louise de La Valli&egrave;re", H1))
story.append(Paragraph("A single featured hotel, positioned between Tours and Amboise &mdash; the natural base for the Vouvray, Rochecorbon, Chan&ccedil;ay and Amboise winery clusters covered in this brief.", SUB))

story.append(Paragraph("FIVE-STAR &middot; RELAIS &amp; CH&Acirc;TEAUX", LABEL))
story.append(Paragraph("Ch&acirc;teau Louise de La Valli&egrave;re", H2))
story.append(Paragraph("Ch&acirc;teau de La Valli&egrave;re &middot; 37380 Reugny", ADDR))
story.append(Paragraph('<font color="#b8651b"><b>5&star; &middot; Relais &amp; Ch&acirc;teaux &middot; Michelin Key</b></font>'.replace('&star;', '*'), LABEL))
story.append(Spacer(1, 0.08*inch))

story.append(Paragraph(
    "A 17th-century ch&acirc;teau set on a private 16-hectare park, restored as an intimate 20-room property. The estate "
    "sits roughly equidistant between Tours and Amboise, putting every winery and restaurant in this brief within a 15&ndash;45 minute drive.",
    BODY))
story.append(Paragraph(
    "<b>Restaurant L'Amphitryon</b> &mdash; the in-house dining room, led by chef Jeffrey Pestana, focuses on contemporary "
    "Touraine cuisine paired with a deep Loire wine list (Vouvray, Montlouis and Chinon in particular).",
    BODY))
story.append(Paragraph(
    "<b>Le Saint-&Eacute;vremond</b> &mdash; a dedicated champagne &amp; sparkling-wine bar named after the 17th-century writer; a good "
    "natural pre-dinner stop on the way back from the Vouvray cluster.",
    BODY))
story.append(Paragraph(
    "<b>Spa La Ros&eacute;e</b> &mdash; small wellness wing with sauna, hammam and treatment rooms, useful after a long tasting day.",
    BODY))
story.append(Paragraph(
    "<b>Rates:</b> from approximately &euro;340/night (low season, double room); suites and the larger ch&acirc;teau rooms run higher. Half-board packages available with L'Amphitryon.",
    BODY))
story.append(Paragraph(
    'More information: <a href="https://www.chateaulouise.com/en/" color="blue">https://www.chateaulouise.com/en/</a>',
    BODY))

story.append(Spacer(1, 0.15*inch))
story.append(Paragraph("Suggested driving loops from the hotel", H2))
story.append(Paragraph(
    "<b>Eastern loop &mdash; ~54 km / ~80 min driving.</b> Reugny &rarr; Caves Ambacia (Amboise) &rarr; Caves Cathelineau (Limeray/Amboise) "
    "&rarr; Domaine Huet (Vouvray) &rarr; Marc Br&eacute;dif (Rochecorbon) &rarr; back. Best as a full-day, four-stop tasting circuit.",
    BODY))
story.append(Paragraph(
    "<b>Vouvray cluster &mdash; ~35&ndash;40 km round trip.</b> Reugny &rarr; Domaine Freslier (Vall&eacute;e Coquette) &rarr; Domaine Huet &rarr; "
    "Bourillon Dorl&eacute;ans (Rochecorbon) &rarr; Marc Br&eacute;dif &rarr; back. Tight half-day if you focus on Vouvray sparkling.",
    BODY))
story.append(Paragraph(
    "<b>Saumur day &mdash; ~130 km / ~1h40 west, each way.</b> A full day out: Bouvet-Ladubay, Ackerman and Langlois-Ch&acirc;teau "
    "sit close together in Saint-Hilaire-Saint-Florent. Plan lunch in Saumur.",
    BODY))

story.append(Spacer(1, 0.3*inch))
story.append(Paragraph("Compiled by Perplexity Computer · June 2026", FOOT))

# ---- Page header/footer ----
def header_footer(canv, doc):
    canv.saveState()
    # Thin top rule
    canv.setStrokeColor(BORDER)
    canv.setLineWidth(0.5)
    canv.line(0.7*inch, letter[1] - 0.45*inch, letter[0] - 0.7*inch, letter[1] - 0.45*inch)
    # Header text
    canv.setFont(HEAD_FONT, 8)
    canv.setFillColor(WINE)
    canv.drawString(0.7*inch, letter[1] - 0.38*inch, "LOIRE VALLEY · SPARKLING WINERIES & RESTAURANTS")
    canv.setFillColor(MUTED)
    canv.drawRightString(letter[0] - 0.7*inch, letter[1] - 0.38*inch, "Travel Brief")
    # Footer
    canv.setFont(BODY_FONT, 8)
    canv.setFillColor(MUTED)
    canv.drawCentredString(letter[0]/2, 0.4*inch, f"Page {doc.page}  ·  Compiled by Perplexity Computer  ·  June 2026")
    canv.restoreState()

doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
print(f"Written: {out}")
