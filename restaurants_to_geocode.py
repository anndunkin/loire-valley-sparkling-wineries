import urllib.request, urllib.parse, json, time

restaurants = [
    # Saumur area
    ("Fontevraud L'Ermitage", "Fontevraud Le Restaurant, Fontevraud-l'Abbaye, France", "Saumur area", "Michelin 1 Star"),
    ("La Table By Mi-K'L", "7 Place Dupetit-Thouars, 49400 Saumur, France", "Saumur", "Michelin Bib Gourmand"),
    ("L'Essentiel", "11 rue Raspail, 49400 Saumur, France", "Saumur", "Michelin Bib Gourmand"),
    ("Le Cellier", "52 rue Saint-Nicolas, 49400 Saumur, France", "Saumur", "TripAdvisor 4.9"),
    ("Masama", "5 place de la Bilange, 49400 Saumur, France", "Saumur", "Michelin Guide"),
    ("Le Boeuf Noisette", "29 rue Molière, 49400 Saumur, France", "Saumur", "Michelin Guide"),
    ("L'Escargot", "30 rue du Maréchal-Leclerc, 49400 Saumur, France", "Saumur", "Michelin Guide"),
    ("L'Alchimiste", "6 rue de Lorraine, 49400 Saumur, France", "Saumur", "Gault & Millau"),
    ("La Table du Château Gratien", "94 route de Montsoreau, 49400 Saumur, France", "Saumur", "Michelin Guide"),
    # Amboise
    ("Château de Pray", "Rue du Cèdre, 37530 Chargé, France", "Amboise area", "Michelin 1 Star"),
    ("Les Arpents", "5 rue de Bretonneau, 37400 Amboise, France", "Amboise", "Michelin Bib Gourmand"),
    ("La Planque", "5 rue Racine, 37400 Amboise, France", "Amboise", "TripAdvisor 4.9"),
    ("Restaurant Berthelot", "1 rue Berthelot, 37400 Amboise, France", "Amboise", "Gault & Millau"),
    ("Restaurant l'Îlot", "Amboise, France", "Amboise", "TripAdvisor 4.7"),
    ("La Fourchette", "9 rue Malebranche, 37400 Amboise, France", "Amboise", "TripAdvisor 4.6"),
    ("Chez Bruno", "40 place Michel Debré, 37400 Amboise, France", "Amboise", "Gault & Millau"),
    ("La Cave Aux Fouées", "476 quai des Violettes, 37400 Amboise, France", "Amboise", "TripAdvisor 4.0"),
    # Vouvray/Tours/Rochecorbon
    ("L'Évidence", "Place des Marronniers, 37250 Montbazon, France", "Montbazon", "Michelin 1 Star"),
    ("Les Hautes Roches", "86 quai de la Loire, 37210 Rochecorbon, France", "Rochecorbon", "Michelin Guide"),
    ("Les Gueules Noires", "66 rue de la Vallée Coquette, 37210 Vouvray, France", "Vouvray", "TripAdvisor 4.4"),
    ("La Roche Le Roy", "55 route de Saint-Avertin, 37200 Tours, France", "Tours", "Michelin Plate"),
    ("Les Bartavelles", "52 rue Colbert, 37000 Tours, France", "Tours", "Michelin Guide"),
    ("Nobuki", "11 rue de la Préfecture, 37000 Tours, France", "Tours", "Michelin Guide"),
    ("Domaine de la Tortinière", "Les Gués de Veigné, 37250 Veigné, France", "Veigné", "Michelin Guide"),
    ("La Deuvalière", "18 rue de la Monnaie, 37000 Tours, France", "Tours", "Michelin Plate"),
]

results = []
for name, addr, area, rating in restaurants:
    q = urllib.parse.quote(addr)
    url = f"https://nominatim.openstreetmap.org/search?q={q}&format=json&limit=1"
    req = urllib.request.Request(url, headers={"User-Agent": "winery-mapper/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read())
            if data:
                results.append({"name": name, "addr": addr, "area": area, "rating": rating,
                                "lat": float(data[0]["lat"]), "lon": float(data[0]["lon"])})
                print(f"OK   {name}: {data[0]['lat']}, {data[0]['lon']}")
            else:
                results.append({"name": name, "addr": addr, "area": area, "rating": rating, "lat": None, "lon": None})
                print(f"MISS {name}")
    except Exception as e:
        print(f"ERR  {name}: {e}")
        results.append({"name": name, "addr": addr, "area": area, "rating": rating, "lat": None, "lon": None})
    time.sleep(1.1)

with open("/home/user/workspace/restaurants_geocoded.json", "w") as f:
    json.dump(results, f, indent=2)
print(f"\nTotal: {len(results)} | Missed: {sum(1 for r in results if r['lat'] is None)}")
